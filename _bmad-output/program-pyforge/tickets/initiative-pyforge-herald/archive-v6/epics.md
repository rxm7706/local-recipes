---
epics_role: canonical
# The single canonical story source for this station: every `### Story` heading here maps
# 1:1 to a sprint-status-ledger.yaml story key. Exactly one `canonical` per station (marshal:AD-72).
project_name: pyforge-herald
epicCount: 75  # 2026-12-07: Epic 75 appended (herald's converted history passes v7's rules; Stories 75.1 and 75.2, each blocked; no capability of this Spec minted or amended for it); 75 epic keys in the ledger after this commit's sync (measured). Earlier: 74  # 2026-12-06: Epic 74 appended (six capabilities amended, none minted; Stories 74.1 to 74.6, each blocked); 74 epic keys in the ledger after this commit's sync (measured). Epics 70 to 73 were appended on 2026-11-29, 2026-12-03 and 2026-12-05 without this count moving. Earlier: 69  # 2026-11-29 (later): Epic 69 appended (CAP-67; Stories 69.1, 69.2); 69 epic keys in the ledger after this commit's sync (measured). Earlier: 68  # 2026-11-29: Epic 68 appended (a chore under CAP-66; Story 68.1); 68 epic keys in the ledger after this commit's sync (measured). Earlier: 67  # 2026-11-28 (herald's outputs state the present and stay current): Epic 67 appended; 67 epic keys in the ledger after this commit's sync (measured). Earlier: 52  # 2026-11-10 (cutover readiness mint, herald unit): Epics 50, 51 and 52 appended (Epic 50 under spec-pyforge-herald CAP-62 and the Spec's marker and text truth; Epic 51 under CAP-46 and spec-python-foundry-cutover:CAP-14; Epic 52 a relay of spec-pyforge-steward:CAP-175 and a fix under CAP-38); 52 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-27 (absorbed Spec folders to the archive home): Epic 49 appended (a chore under spec-one-chain-per-station:CAP-11; Story 49.1); 49 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26 (one archive home): Epic 48 appended (a chore under spec-one-chain-per-station:CAP-11; Story 48.1); 48 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26: Epic 47 minted (a chore under spec-one-chain-per-station CAP-5 as amended and CAP-3; Story 47.1); 47 epic keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-25: Epic 46 minted (a chore under spec-one-chain-per-station CAP-5 and CAP-3; Story 46.1); 46 epic keys in the ledger. 2026-10-16: Epic 45 minted (a fix under CAP-61; Story 45.1 done in the same PR, with its review fixes); 45 epic keys in the ledger. 2026-10-14 (latest): Epic 44 minted (a fix under CAP-52; Story 44.1 done in the same PR); 44 epic keys in the ledger. 2026-10-14 (later): Epics 41-43 minted (41 a fix under CAP-52/CAP-44; 42 under CAP-60; 43 under CAP-61); 43 epic keys in the ledger (fleet_scan.parse_sprint_status). 2026-10-14: Epic 39 minted (spec-pyforge-herald CAP-59); 40 epic keys in the ledger (fleet_scan.parse_sprint_status), counting Epic 40, which its 2026-10-12 mint did not bump. 2026-10-11 (later): Epic 38 minted (fix, no CAP); 38 epic keys in the ledger (fleet_scan.parse_sprint_status). 2026-10-11: Epic 37 minted (fix, no CAP); 37 epic keys in the ledger (fleet_scan.parse_sprint_status). 2026-10-10 (later): Epic 36 minted (fix, no CAP); 36 epic keys in the ledger (fleet_scan.parse_sprint_status). 2026-10-07: re-measured, 35 epic keys in the ledger (fleet_scan.parse_sprint_status); Epics 33-35 had been minted 2026-09-29..10-03 without a bump. 2026-09-28 (night): Epics 29-32 appended (spec-pyforge-herald CAP-54..CAP-57); 32 epic keys in the ledger (measured with fleet_scan.parse_sprint_status; 28 before this mint). 2026-09-28: Epic 28 appended (spec-pyforge-herald CAP-53); 28 epic keys in the ledger (measured with fleet_scan.parse_sprint_status; 27 before this mint). 2026-09-27: Epic 27 appended (spec-pyforge-herald CAP-52); 27 epic keys in the ledger (measured with fleet_scan.parse_sprint_status; 26 before this mint). Prior 2026-09-13: Epic 22 added (spec-pyforge-pages) — the 22 had gone stale by four epics (23-26 never bumped it). Dated snapshot; the ledger enumerates.
storyCount: 212  # 2026-12-07: +2 for Stories 75.1 and 75.2 (two chores, minted blocked; no flag); 212 story keys in the ledger after this commit's sync (measured). Earlier: 210  # 2026-12-06: +6 for Stories 74.1 to 74.6 (five chores and one docs Story, minted blocked; no flag); 210 story keys in the ledger after this commit's sync (measured), which also counts the five Stories of Epics 70 to 73. Earlier: 199  # 2026-11-29 (later): +2 for Stories 69.1 and 69.2 (features under CAP-67, flag pyforge.herald.deck_history); 199 story keys in the ledger after this commit's sync (measured). Earlier: 197  # 2026-11-29: +1 for Story 68.1 (chore under CAP-66, no flag); 197 story keys in the ledger after this commit's sync (measured). Earlier: 196  # 2026-11-28: +20 for Stories 67.1-67.20, all minted backlog; 196 story keys in the ledger after this commit's sync (measured). Earlier: 160  # 2026-11-10 (cutover readiness mint, herald unit): +8 for Stories 50.1-50.4, 51.1-51.2 and 52.1-52.2 (50.1, 52.1 and 52.2 minted backlog; 50.2, 50.3, 50.4, 51.1 and 51.2 minted blocked on a forward dependency, the 2026-11-10 policy for every station; 50.3 a feature with flag-exempt detector-or-gate, 51.1 a fix, 51.2 docs, 52.2 a fix, the rest chores; no flag); 160 story keys in the ledger after this commit's sync, 152 done (measured). Earlier: # 2026-11-01 (EGM fleet audit): +1 for Story 42.4 (fix under CAP-59 and CAP-60, no CAP, no flag; backlog at mint, done the same day); 152 story keys in the ledger, 152 done (measured). Earlier: # 2026-10-27 (absorbed Spec folders to the archive home): +1 for Story 49.1 (chore, no CAP, no flag); 151 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26 (one archive home): +1 for Story 48.1 (chore, no CAP, no flag); 150 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-26: +1 for Story 47.1 (chore, no CAP, no flag); 149 story keys in the ledger after this commit's sync (measured). Earlier: # 2026-10-25: +1 for Story 46.1 (chore, no CAP, no flag). 2026-10-16: +1 for Story 45.1 (fix under CAP-61, no CAP, no flag). 2026-10-14 (latest): +1 for Story 44.1 (fix, done), on top of Story 30.3. 2026-10-14 (archivo-expanded, merged after the Pages redesign chain): +1 for Story 30.3 (fix under CAP-55, no CAP, no flag); 145 story keys in the ledger, 132 done (fleet_scan.parse_sprint_status). Earlier: 2026-10-14 (later): +11 for Stories 41.1, 42.1-42.3 and 43.1-43.7 (the Pages redesign); 144 story keys in the ledger (fleet_scan.parse_sprint_status). 2026-10-14: +1 for Story 39.1 (feature under CAP-59, flag pyforge.herald.ci_surfaces_tile); 133 story keys in the ledger, 132 done (fleet_scan.parse_sprint_status), counting Story 40.1, which its 2026-10-12 mint did not bump. 2026-10-11 (later): +1 for Story 38.1 (fix, no CAP; minted blocked on steward 93.1); 131 story keys in the ledger, 130 done once Stories 36.1 and 37.1 landed (fleet_scan.parse_sprint_status). 2026-10-11: +1 for Story 37.1 (fix, no CAP); 130 story keys in the ledger, 128 done once Story 19.2 landed (fleet_scan.parse_sprint_status). 2026-10-10 (later): +1 for Story 36.1 (fix, no CAP); 129 story keys in the ledger, 126 done (fleet_scan.parse_sprint_status). 2026-10-08 (fix chain): +3 for Stories 31.3, 32.2 and 32.3 (fixes, no CAP); 128 story keys in the ledger, 121 done (fleet_scan.parse_sprint_status). 2026-10-08: +1 for Story 27.6 (fix, no CAP); 125 story keys in the ledger, 116 done once Stories 30.2, 33.1 and 34.1 landed (fleet_scan.parse_sprint_status). 2026-10-07: re-measured, 124 story keys in the ledger (fleet_scan.parse_sprint_status), 108 done; Stories 33.1, 34.1, 35.1 and 35.2 had been minted without a bump. 2026-09-28 (night): +7 for Epics 29-32 / Stories 29.1-29.2, 30.1-30.2, 31.1-31.2, 32.1 (120 story keys in the ledger, measured; 113 before this mint; 29.1 and 29.2 are minted blocked on steward 74.1). 2026-09-28: +2 for Epic 28 / Stories 28.1-28.2 (113 story keys in the ledger, measured; 111 before this mint). 2026-09-27 (later): +1 for Story 27.5 (operator ruling D8; its ledger key is minted blocked on steward 71.2), 111 story keys in the ledger, measured. 2026-09-27: +4 for Epic 27 / Stories 27.1-27.4 (110 story keys in the ledger, measured; 106 before this mint). Prior 2026-09-13: + Story 22.1 — the 55 had gone stale (Epics 13-26 never bumped it). Dated snapshot; the ledger enumerates.
status: in-progress  # 2026-10-16: Epic 45 done (Story 45.1, review fixes landed in the same PR). 2026-10-14 (latest): Epic 44 done (Story 44.1). 2026-10-14 (archivo-expanded): Epic 30 re-opens done -> in-progress with Story 30.3 (backlog; fix under CAP-55). Earlier: 2026-10-14 (later): Epics 41-43 backlog (the Pages deployment, redesigned: M1 hygiene, M2 herald half, M3 one generator). 2026-10-14: Epic 39 (Story 39.1, Deps none; steward Story 99.3 is done) backlog; Epics 38 and 40 done. 2026-10-11 (later): Epic 38 (Story 38.1) backlog, its story blocked on steward 93.1 (cross-station gate); Epics 36 and 37 done. 2026-10-11: Epic 37 (Story 37.1, Deps S-19.2) backlog; Epic 19 done (19.2 landed as PR #2123, merge ba613abab3). 2026-10-10 (later): steward 86.1 landed, so 19.2 moved blocked -> backlog (the pre-authorised flip) and Epic 19 stays in-progress; Epic 36 (Story 36.1, Deps S-19.2) backlog. 2026-10-10: Epic 19 in-progress with 19.2 still blocked, now on the steward story that closes DW-13-6-1 (local-host re-scope); the foundry-side parking is superseded. 2026-09-28 (night): Epics 29-32 (7 stories) backlog; 29.1 and 29.2 blocked on steward Story 74.1, the rest backlog behind station-local Deps. 2026-09-28: Epic 28 (2 stories, both backlog; 28.2 on S-28.1) backlog. 2026-09-27: Epic 27 (5 stories; 27.1-27.4 backlog, 27.5 blocked on steward 71.2) backlog; Epic 19 in-progress with 19.2 blocked on DW-13-6-1. Prior 2026-09-13: Epic 22 opens Story 22.1; Epics 19 and 21 still have unstarted work.
updated: "2026-12-10"   # AMENDED 2026-12-10 (later again; operator ruling (bm) of that day, recorded on docs/dreams/pyforge-steward.md, which narrows (af)): Epic 74's boundary on counts and Stories 74.2 and 74.3 say that only a story whose superseded story spec names no successor converts to dropped, and that one whose spec names a successor takes the successor's status; every Story still blocked, none minted, retitled or renumbered, and no ledger key moved. Earlier   # AMENDED 2026-12-10 (later; the fix round after the independent review of the planning change, and operator ruling (bl) of that day, recorded on docs/dreams/pyforge-steward.md): Epic 74's boundary on ids and Stories 74.1, 74.3 and 75.1 say a requirement line a PRD derives takes a prefixed REQ id; Story 74.6's And clause marks the text under (bi) as the choice's, the session's; Story 75.2 follows v7's migration rule for baseline_revision; every Story still blocked, none minted, retitled or renumbered, and no ledger key moved. Earlier   # AMENDED 2026-12-10 (operator ruling (bi) of that day, recorded on docs/dreams/pyforge-steward.md): Story 74.6's And clause says the operator republishes the ten posters after it; still blocked. Earlier   # AMENDED 2026-12-07 (herald's part of the operator's answers on the move to BMAD v7; the operator's rulings (s) to (bf) of that day, recorded on docs/dreams/pyforge-steward.md): Stories 74.1-74.6 amended in place, each still blocked and none with a story spec, Story 74.5 retitled with its ledger key kept; Epic 75 / Stories 75.1-75.2 minted blocked, none with a story spec, held until the execution pull request has merged and the operator releases them (six capabilities amended again on the Spec, none minted; FR-17.1 to FR-17.4 amended in the PRD; no AD moves); keys through an isolated feed and sprint-ledger-sync; no other epic or story moved. Prior "2026-12-06"   # AMENDED 2026-12-06 (herald's part of the move to BMAD v7; the operator's rulings (a) to (k) of that day, recorded on docs/dreams/pyforge-steward.md): Epic 74 / Stories 74.1-74.6 minted blocked, none with a story spec, held for the v7 execution branch until the operator releases them (six capabilities amended on the Spec, none minted; FR-17.1 to FR-17.4 registered in the PRD; no AD moves); keys through an isolated feed and sprint-ledger-sync; no other epic or story moved. Prior "2026-12-03"   # AMENDED 2026-12-03 (Epic 71 / Story 71.1 minted done, one fix under a capability that already says so; no capability text moves). Prior "2026-11-29"   # AMENDED 2026-11-29 (the deferral burn-down): Epic 70 / Stories 70.1 (chore) and 70.2 (fix) minted in-progress; no capability text moves. Prior 2026-11-29: AMENDED 2026-11-29, later (every version of a deck stays reachable): Epic 69 / Stories 69.1 and 69.2 minted under CAP-67 (FR-16.7; features behind pyforge.herald.deck_history); keys 69-1-herald-deck-history-lists-and-writes-every-version-of-a-deck-s-outputs, 69-2-each-published-infographic-has-a-history-page-on-the-site, epic-69 and epic-69-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync; no other epic or story moved. Earlier   # AMENDED 2026-11-29 (the posters are published and a weekly check keeps watch): Epic 68 / Story 68.1 minted (a chore under CAP-66, realized with no text change; no FR, no AD, no flag); keys 68-1-the-posters-are-published-and-a-weekly-check-keeps-watch, epic-68 and epic-68-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync; no other epic or story moved. Earlier "2026-11-28"   # AMENDED 2026-11-28 (herald's outputs state the present and stay current): Epic 67 / Stories 67.1-67.20 minted under CAP-65 and CAP-66 (FR-16.1..FR-16.6) and the capabilities amended and retired that day. Prior 2026-11-26: AMENDED 2026-11-26 (the dossier states the present): Epic 55 / Story 55.1 minted under CAP-64 (FR-12.6) and CAP-46 as amended (FR-12.5). Prior 2026-11-22: AMENDED 2026-11-22 (the Pages site reads as one product): Epic 53 / Stories 53.1 and 53.2 minted under CAP-63 (FR-15.1, FR-15.2). Prior 2026-11-12: AMENDED 2026-11-12 (cutover readiness, landed; herald Story 50.2): the chain closes on what landed -- Stories 50.1, 50.3, 50.4, 51.1, 51.2, 52.1 and 52.2 built and reviewed on branch cutover-readiness-2026-11-10, and Story 50.2 closing it; no epic, story, Status line or ledger key moves here (the change's ledger close promotes the eight keys). See § Currency reconciliation — 2026-11-12 (cutover readiness, landed). Prior "2026-11-10"   # AMENDED 2026-11-10 (cutover readiness mint, herald unit): Epics 50-52 / Stories 50.1-50.4, 51.1-51.2, 52.1-52.2 minted (50.1, 52.1 and 52.2 backlog; 50.2, 50.3, 50.4, 51.1 and 51.2 blocked on a forward dependency, unblocked only with operator confirmation) from the station Dream's 2026-11-10 (cutover readiness) entry and the operator rulings of 2026-11-10; spec-pyforge-herald CAP-62 minted and CAP-46 amended; PRD FR-14.1 registered and FR-12.5 amended; no AD; keys through the Tier-3 feed and sprint-ledger-sync. See § Currency reconciliation — 2026-11-10 (cutover readiness). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (arch -> epics); no CAP, FR or AD is minted. Prior "2026-11-01"   # AMENDED 2026-11-01 (EGM fleet audit, marshal Story 113.7): Story 42.4 minted (a fix under spec-pyforge-herald CAP-59 and CAP-60, no CAP, no flag; in-PR: 42.4; backlog: none) into its done Epic 42; append-only notes on Stories 42.1 (Then line, Lane 1 link only for an absolute lane1.href; HER-D-C2) and 42.3 (Then and And lines, pages.mts and the inclusion-scoped absence grep, as its Surface line; HER-D-R5, HER-D-C4); key 42-4-the-status-pages-pin-their-snapshot-lines through the Tier-3 feed and sprint-ledger-sync, which rolls epic-42 up from done to in-progress for the new backlog story (doctor Story 41.5); no other epic or story moved. Later 2026-11-01: Story 42.4 implemented, reviewed and promoted to done (42-4-the-status-pages-pin-their-snapshot-lines done; epic-42 back to done). RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): arch->epics cascade for the spine's § Currency reconciliation — 2026-11-01 (EGM fleet audit), no AD moved and no epic or story beyond 42.4 added or changed; the Epic List table re-measured from the ledger (E42 4/4; E47, E48 and E49 added; 152 stories, 152 done). See § Currency reconciliation — 2026-11-01 (EGM fleet audit). Prior "2026-10-27"   # AMENDED 2026-10-27 (absorbed Spec folders to the archive home): Epic 49 / Story 49.1 minted in-progress under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 9 absorbed Spec folders move to archive/<original path>; keys 49-1, epic-49 (in-progress) and epic-49-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior "2026-10-26"   # AMENDED 2026-10-26 (one archive home): Epic 48 / Story 48.1 minted done under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 10 archived satellite Dreams left docs/dreams/ for archive/docs/dreams/, their bodies verbatim in the station Dream; keys 48-1, epic-48 (done) and epic-48-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior "2026-10-26"   # AMENDED 2026-10-26 (every requirement derives from a capability): Epic 47 / Story 47.1 minted (chore under spec-one-chain-per-station CAP-5 as amended and CAP-3; no CAP, no flag): the Spec's 20 placeholder titles, 12 'See absorbed' bullets and 8 cut bullets restored from the pre-fold text; keys 47-1 (in-progress), epic-47 (in-progress) and epic-47-retrospective (optional) added; no other epic or story moved. Prior "2026-10-25"   # AMENDED 2026-10-25 (latest): Story 46.1 and Epic 46 promoted to done in the five-station FR-arrow chain PR after its independent review (Status lines, story spec and ledger keys through the Tier-3 feed and sprint-ledger-sync); no other epic or story moved. Earlier 2026-10-25: RE-STAMPED 2026-10-25 (the PRD's FR arrows were mapped by section, not traced): Epic 46 / Story 46.1 added (a chore under spec-one-chain-per-station CAP-5 and CAP-3, no CAP, no flag; operator rulings "Do rows 1-5 in one PR" and "CAP-11..13 (Recommended)"): eleven herald PRD FR arrows (eight, then three more and one amended on the independent review) are re-pointed at the Spec capabilities that realize them; keys 46-1 (backlog), epic-46 (backlog) and epic-46-retrospective (optional) added; arch->epics cascade for the spine's re-stamp of the same date; no other epic or story moved. Prior "2026-10-16"   # AMENDED 2026-10-16: Epic 45 / Story 45.1 minted (the built-site tests install docs-site first) and, after its independent review, re-stated for the npm-free laptop gate and promoted to done; the Epic List table regains E41-E45 from the ledger. Prior: AMENDED 2026-10-15: Stories 42.1 and 42.3 `Surface:` lines re-pointed in place after Story 43.7 retired docsite/ (marked in each line; no story, AC or ledger key moved). Prior: AMENDED 2026-10-14 (latest; every docs page is empty): Epic 44 / Story 44.1 minted and fixed (a fix under spec-pyforge-herald CAP-52; no CAP, no flag). Prior: AMENDED 2026-10-14 (later; the Pages deployment, redesigned): Epics 41-43 / Stories 41.1, 42.1-42.3, 43.1-43.7 minted via bmad-spec from the Dream entry of 2026-10-13 and the operator rulings of that day (CAP-60, CAP-61; FR-12.1..FR-12.5; AD-21 amended, AD-23 added; Epic 41 a fix, no CAP). Prior: AMENDED 2026-10-14 (ci surfaces on the dossier): Epic 39 / Story 39.1 minted (feature under spec-pyforge-herald CAP-59, FR-11.1; flag pyforge.herald.ci_surfaces_tile) from the operator's order of 2026-10-13 to mint the CI-pause readers once steward Story 99.3 landed (it landed that day): the dossier's CI surfaces tile renders every surface that is not live from a committed copy of `pyforge steward ci status --json`; keys 39-1 (backlog), epic-39 (backlog) and epic-39-retrospective (optional) added; no other key moved. The Epic List table gains E39 and the E40 row Epic 40's mint left out, E38 reads 1/1, and epicCount and storyCount are re-measured. See § Currency reconciliation — 2026-10-14. Earlier: AMENDED 2026-10-12 (the docs home leads to the herald pages): Epic 40 / Story 40.1 minted (feature under spec-pyforge-herald CAP-58, FR-8.6, AD-21 amended; flag-exempt docs-only) from the operator rulings "Sidebar group + top menu (Recommended)", "Herald (Recommended)" and "Seed on herald Dream (Recommended)"; Epic 39 stays reserved by the ci-pause plan; keys 40-1 (backlog), epic-40 (backlog) and epic-40-retrospective (optional) added; no other epic or story moved. Earlier: AMENDED 2026-10-11 (django-herald lint clean): Epic 38 / Story 38.1 minted (fix, no CAP, no flag) from the operator ruling "Gate all, clean herald (Recommended)": django-herald clears its lint findings under the [tool.ruff] table steward Story 93.1 lands and leaves the not-yet-clean list; its ledger key is minted blocked on steward 93.1 (cross-station gate); the Epic List table gains E38 (1/0) and its stale E36 and E37 cells are fixed (1/1 each; 131 stories, 130 done). See § Currency reconciliation — 2026-10-11 (later). Prior: AMENDED 2026-10-11 (portal without herald): Epic 37 / Story 37.1 minted (fix, no CAP, no flag, Deps S-19.2) from the operator ruling "Mint a herald fix story (Recommended)": the django-herald portal imports pyforge.herald at module load, so the platform-dev host's URLconf cannot load (DW-herald-19-2-1, recorded when 19.2 landed as PR #2123); the Epic List table gains E37 (1/0) and its stale E19 cell is fixed (4/4 after 19.2 landed; 130 stories, 128 done). See § Currency reconciliation — 2026-10-11. Prior: AMENDED 2026-10-10 (sidecar): Story 19.2 re-scoped again by the operator ruling "Via the sidecar (Recommended)": the host is the platform host from platform-dev and herald's webhook runs in the mcp-host sidecar (steward Story 87.3's forward), both on loopback; gate = steward 87-3-the-host-forwards-herald-s-webhooks-to-the-mcp-host-sidecar; key flipped backlog -> blocked (one-flip rule as for 86.1); spec ready-for-dev -> blocked; Epic 19 gains a dated re-scope line; heading and key unchanged; the Epic List's stale E27 cell fixed (6/6, total 127 done after 27.5 landed); no story, CAP, FR or AD added. See § Currency reconciliation — 2026-10-10 (sidecar). Prior: AMENDED 2026-10-10 (gate flip): Story 27.5's gate cleared (steward 71.2 done on main, PR #1968); its key flipped blocked -> backlog by the operator's ruling "yes flip the six cleared stories and dispatch them" and its Status line reads backlog; no epic, story, CAP or FR added or changed. Prior: AMENDED 2026-10-10 (later): Story 19.2's gate cleared (steward 86.1 done on main, PR #2056), its key flipped blocked -> backlog under the ruling's pre-authorisation, its AC7 reads "unchanged by this story", and Epic 19 gains a dated Gate cleared line; Epic 36 / Story 36.1 minted (fix, no CAP, no flag, Deps S-19.2) from the operator ruling "Archive after 19.2"; the Epic List table re-measured (E31 3/3, E32 3/3, E36 1/0; 129 stories, 126 done). See § Currency reconciliation — 2026-10-10 (later). Prior: AMENDED 2026-10-10 (19.2 local-host re-scope): Story 19.2 re-scoped by the operator ruling of 2026-10-10 ("go with option 1, local host"): host = the platform's one ASGI host on pyforge-foundry-full-stack (PostgreSQL 17, loopback only), store = SQLite at the primary checkout's .herald/herald.db, gate = the steward story that closes DW-13-6-1 (86-1-deploy-perimeter-renders-the-asgi-application-it-is-given); heading, ledger key and `blocked` status unchanged; no story added, no CAP, FR or AD moved; Epic 19 gains a dated re-scope line. Prior: AMENDED 2026-10-08 (fix chain): Stories 31.3 (Epic 31: the public Pages build loads no third-party resource from herald's own pages), 32.2 (Epic 32: the native pptx export carries every speaker note and every text block) and 32.3 (Epic 32: the native pptx export takes its fonts, colours and spacing from the design tokens) minted (fixes, no CAP, no flag); epic-32 re-opens to in-progress with them. The Epic List table re-measured from the ledger (E27 6/5, E31 3/0, E32 3/1; 128 stories, 121 done). Prior: AMENDED 2026-10-08 (docs-site helper): Story 27.6 minted (fix, no CAP, no flag) in Epic 27: the docs site builds from a clean checkout. The Epic List table re-measured from the ledger (E27 6/1; E28, E29 and E30 2/2, E33 and E34 1/1 after their landings; 125 stories, 116 done). Prior: RE-STAMPED 2026-10-07: chain-currency cascade (arch -> epics) validated against the spine's § Currency reconciliation — 2026-10-07 (no AD amended); no epic or story added or changed; the Epic List table and epicCount/storyCount re-measured from the ledger (35 epics, 124 stories, 108 done). See § Currency reconciliation — 2026-10-07. Prior: RE-STAMPED 2026-10-03 (night): Story 35.2 added to Epic 35 (fix: Story 35.1's post-landing follow-ups). Prior: RE-STAMPED 2026-10-03 (Phase 4+5): Epic 35 / Story 35.1 minted (fix, no CAP): herald's 21 open medium and low deferrals, operator rulings of 2026-10-03. Prior: RE-STAMPED 2026-09-29 (evening): Epic 34 / Story 34.1 minted (spec-one-chain-per-station CAP-11 relay; no herald CAP or FR). Prior 2026-09-29   # RE-STAMPED 2026-09-29: Epic 33 / Story 33.1 minted (spec-one-chain-per-station CAP-11 relay; no herald CAP or FR). Prior 2026-09-28 (night): chain-currency cascade (spec -> PRD -> arch -> epics) for FR-10.1..FR-10.6 / CAP-54..CAP-57; Epics 29-32 / Stories 29.1-29.2, 30.1-30.2, 31.1-31.2, 32.1 minted; amended the same night: every flagged story names its reader (pyforge.core.flags.read_boolean, steward 75.1's contract; django_pyforge.flags on portal paths). Prior 2026-09-28 Prior: AMENDED 2026-10-14 (archivo-expanded): Story 30.3 minted in Epic 30 (fix under spec-pyforge-herald CAP-55 / Story 30.1; no CAP, no flag) from the Dream's 2026-10-14 (archivo-expanded) entry; merged after the Pages redesign chain (Epics 41-43). Earlier: AMENDED 2026-10-14 (later; the Pages deployment, redesigned): Epics 41-43 / Stories 41.1, 42.1-42.3, 43.1-43.7 minted via bmad-spec from the Dream entry of 2026-10-13 and the operator rulings of that day (CAP-60, CAP-61; FR-12.1..FR-12.5; AD-21 amended, AD-23 added; Epic 41 a fix, no CAP). Prior: AMENDED 2026-10-14 (ci surfaces on the dossier): Epic 39 / Story 39.1 minted (feature under spec-pyforge-herald CAP-59, FR-11.1; flag pyforge.herald.ci_surfaces_tile) from the operator's order of 2026-10-13 to mint the CI-pause readers once steward Story 99.3 landed (it landed that day): the dossier's CI surfaces tile renders every surface that is not live from a committed copy of `pyforge steward ci status --json`; keys 39-1 (backlog), epic-39 (backlog) and epic-39-retrospective (optional) added; no other key moved. The Epic List table gains E39 and the E40 row Epic 40's mint left out, E38 reads 1/1, and epicCount and storyCount are re-measured. See § Currency reconciliation — 2026-10-14. Earlier: AMENDED 2026-10-12 (the docs home leads to the herald pages): Epic 40 / Story 40.1 minted (feature under spec-pyforge-herald CAP-58, FR-8.6, AD-21 amended; flag-exempt docs-only) from the operator rulings "Sidebar group + top menu (Recommended)", "Herald (Recommended)" and "Seed on herald Dream (Recommended)"; Epic 39 stays reserved by the ci-pause plan; keys 40-1 (backlog), epic-40 (backlog) and epic-40-retrospective (optional) added; no other epic or story moved. Earlier: AMENDED 2026-10-11 (django-herald lint clean): Epic 38 / Story 38.1 minted (fix, no CAP, no flag) from the operator ruling "Gate all, clean herald (Recommended)": django-herald clears its lint findings under the [tool.ruff] table steward Story 93.1 lands and leaves the not-yet-clean list; its ledger key is minted blocked on steward 93.1 (cross-station gate); the Epic List table gains E38 (1/0) and its stale E36 and E37 cells are fixed (1/1 each; 131 stories, 130 done). See § Currency reconciliation — 2026-10-11 (later). Prior: AMENDED 2026-10-11 (portal without herald): Epic 37 / Story 37.1 minted (fix, no CAP, no flag, Deps S-19.2) from the operator ruling "Mint a herald fix story (Recommended)": the django-herald portal imports pyforge.herald at module load, so the platform-dev host's URLconf cannot load (DW-herald-19-2-1, recorded when 19.2 landed as PR #2123); the Epic List table gains E37 (1/0) and its stale E19 cell is fixed (4/4 after 19.2 landed; 130 stories, 128 done). See § Currency reconciliation — 2026-10-11. Prior: AMENDED 2026-10-10 (sidecar): Story 19.2 re-scoped again by the operator ruling "Via the sidecar (Recommended)": the host is the platform host from platform-dev and herald's webhook runs in the mcp-host sidecar (steward Story 87.3's forward), both on loopback; gate = steward 87-3-the-host-forwards-herald-s-webhooks-to-the-mcp-host-sidecar; key flipped backlog -> blocked (one-flip rule as for 86.1); spec ready-for-dev -> blocked; Epic 19 gains a dated re-scope line; heading and key unchanged; the Epic List's stale E27 cell fixed (6/6, total 127 done after 27.5 landed); no story, CAP, FR or AD added. See § Currency reconciliation — 2026-10-10 (sidecar). Prior: AMENDED 2026-10-10 (gate flip): Story 27.5's gate cleared (steward 71.2 done on main, PR #1968); its key flipped blocked -> backlog by the operator's ruling "yes flip the six cleared stories and dispatch them" and its Status line reads backlog; no epic, story, CAP or FR added or changed. Prior: AMENDED 2026-10-10 (later): Story 19.2's gate cleared (steward 86.1 done on main, PR #2056), its key flipped blocked -> backlog under the ruling's pre-authorisation, its AC7 reads "unchanged by this story", and Epic 19 gains a dated Gate cleared line; Epic 36 / Story 36.1 minted (fix, no CAP, no flag, Deps S-19.2) from the operator ruling "Archive after 19.2"; the Epic List table re-measured (E31 3/3, E32 3/3, E36 1/0; 129 stories, 126 done). See § Currency reconciliation — 2026-10-10 (later). Prior: AMENDED 2026-10-10 (19.2 local-host re-scope): Story 19.2 re-scoped by the operator ruling of 2026-10-10 ("go with option 1, local host"): host = the platform's one ASGI host on pyforge-foundry-full-stack (PostgreSQL 17, loopback only), store = SQLite at the primary checkout's .herald/herald.db, gate = the steward story that closes DW-13-6-1 (86-1-deploy-perimeter-renders-the-asgi-application-it-is-given); heading, ledger key and `blocked` status unchanged; no story added, no CAP, FR or AD moved; Epic 19 gains a dated re-scope line. Prior: AMENDED 2026-10-08 (fix chain): Stories 31.3 (Epic 31: the public Pages build loads no third-party resource from herald's own pages), 32.2 (Epic 32: the native pptx export carries every speaker note and every text block) and 32.3 (Epic 32: the native pptx export takes its fonts, colours and spacing from the design tokens) minted (fixes, no CAP, no flag); epic-32 re-opens to in-progress with them. The Epic List table re-measured from the ledger (E27 6/5, E31 3/0, E32 3/1; 128 stories, 121 done). Prior: AMENDED 2026-10-08 (docs-site helper): Story 27.6 minted (fix, no CAP, no flag) in Epic 27: the docs site builds from a clean checkout. The Epic List table re-measured from the ledger (E27 6/1; E28, E29 and E30 2/2, E33 and E34 1/1 after their landings; 125 stories, 116 done). Prior: RE-STAMPED 2026-10-07: chain-currency cascade (arch -> epics) validated against the spine's § Currency reconciliation — 2026-10-07 (no AD amended); no epic or story added or changed; the Epic List table and epicCount/storyCount re-measured from the ledger (35 epics, 124 stories, 108 done). See § Currency reconciliation — 2026-10-07. Prior: RE-STAMPED 2026-10-03 (night): Story 35.2 added to Epic 35 (fix: Story 35.1's post-landing follow-ups). Prior: RE-STAMPED 2026-10-03 (Phase 4+5): Epic 35 / Story 35.1 minted (fix, no CAP): herald's 21 open medium and low deferrals, operator rulings of 2026-10-03. Prior: RE-STAMPED 2026-09-29 (evening): Epic 34 / Story 34.1 minted (spec-one-chain-per-station CAP-11 relay; no herald CAP or FR). Prior 2026-09-29   # RE-STAMPED 2026-09-29: Epic 33 / Story 33.1 minted (spec-one-chain-per-station CAP-11 relay; no herald CAP or FR). Prior 2026-09-28 (night): chain-currency cascade (spec -> PRD -> arch -> epics) for FR-10.1..FR-10.6 / CAP-54..CAP-57; Epics 29-32 / Stories 29.1-29.2, 30.1-30.2, 31.1-31.2, 32.1 minted; amended the same night: every flagged story names its reader (pyforge.core.flags.read_boolean, steward 75.1's contract; django_pyforge.flags on portal paths). Prior 2026-09-28
# 2026-09-28  # RE-STAMPED: chain-currency cascade (spec -> PRD -> arch -> epics) for FR-9.1..FR-9.2 / CAP-53; Epic 28 / Stories 28.1-28.2 minted. Prior 2026-09-27
# 2026-09-27  # RE-STAMPED: chain-currency cascade (spec -> PRD -> arch -> epics) for FR-8.1..FR-8.5 / CAP-52; Epic 27 / Stories 27.1-27.5 minted (27.5 and the 27.2 rewrite follow the operator rulings of 2026-09-27, D7/D8). Prior 2026-09-25
# 2026-09-25  # RE-STAMPED 2026-09-25: chain-currency cascade (arch -> epics); Epic 26 minted (26.1, spec-python-foundry-cutover fnd:CAP-14). Prior 2026-09-20
---

# pyforge-herald — Epic Breakdown

## Fold provenance (2026-09-17)

Station Spec spec-pyforge-herald reminted absorbed capabilities as CAP-1..47. Historical stories keep sequential epic numbers 1..23; Epic 23 story gaps closed (23.5–23.8 → 23.3–23.6). This heading is the INV-A citation window for the folded set (`spec-pyforge-herald` CAP-1..47).

Rebuilt 2026-08-08 from `sprint-status-ledger.yaml`. The previous file was a
planning-workflow scratch document ("REQUIREMENTS EXTRACTED & VERIFIED", "READY FOR NEXT
STEP", "APPROVED EPIC STRUCTURE (Step 2 Complete)") that listed stories as **bullets**
rather than `### Story` headings and covered only Epics 6-12 — so it declared **zero**
stories in the shape every other station uses, against a 47-story ledger. `INV-D` in
`chain_completeness_check.py` exists because of it, and now fails on that shape.

The prior content is preserved at `epics-planning-scratch-2026-08-08.md`.

## Epic List

| Epic | Title | Stories | Done |
|---|---|---|---|
| **E1** | Foundation — package spine & transport | 6 | 6 |
| **E2** | Deck pull — prototype, marp, bundle | 4 | 4 |
| **E3** | Deck status & stale-mirror detection | 2 | 2 |
| **E4** | Watch — poll, backoff, halt | 3 | 3 |
| **E5** | Export push-back | 2 | 2 |
| **E6** | Foundation — CLI architecture & shared infrastructure | 5 | 5 |
| **E7** | Foundation — web surface | 2 | 2 |
| **E8** | Moment 2 — progress visibility | 4 | 4 |
| **E9** | Moment 3 — success proclamation | 5 | 5 |
| **E10** | Moment 4 — operations notices | 6 | 6 |
| **E11** | Integration testing & automation reliability | 4 | 4 |
| **E12** | Documentation & operator experience | 4 | 4 |
| **E13** | The live backend — a ship records itself | 6 | 6 |
| **E14** | A deck is proven to look right | 3 | 3 |
| **E15** | Editable decks — the PowerPoint-native pipeline | 2 | 2 |
| **E16** | Exporter hook spec | 1 | 1 |
| **E17** | Herald owns its skill, persona, and one portal job | 2 | 2 |
| **E18** | Herald renders, announces and slides with the suite | 3 | 3 |
| **E19** | Herald in effect (fleet readiness 2026-09-09) | 4 | 4 |
| **E20** | The deck family stays current (spec-deck-family-currency) | 14 | 14 |
| **E21** | The whole deck family moves together (spec-deck-family-lockstep) | 12 | 12 |
| **E22** | The public Pages root is one dossier (spec-pyforge-pages) | 1 | 1 |
| **E23** | The Design sync loop — one command keeps every twin and its family true (spec-design-sync-loop) | 6 | 6 |
| **E24** | What Epic 23's four landings deferred (spec-pyforge-herald CAP-48..50) | 3 | 3 |
| **E25** | Herald runs from the Guild env (spec-pyforge-herald CAP-51) | 1 | 1 |
| **E26** | The dossier states the cutover's control plane (spec-python-foundry-cutover fnd:CAP-14) | 1 | 1 |
| **E27** | The docs site matches BMAD-METHOD's pattern (spec-pyforge-herald CAP-52) | 6 | 6 |
| **E28** | Each deck keeps one current version of each export (spec-pyforge-herald CAP-53) | 2 | 2 |
| **E29** | Each current export is also kept in object storage (spec-pyforge-herald CAP-54) | 2 | 2 |
| **E30** | A deck is readable in the browser from its HTML twin (spec-pyforge-herald CAP-55) | 3 | 3 |
| **E31** | The docs site deploys to a second host from the same artifact (spec-pyforge-herald CAP-56) | 3 | 3 |
| **E32** | A deck exports as a native, editable .pptx through pptxgenjs-plus (spec-pyforge-herald CAP-57) | 3 | 3 |
| **E33** | The genesis deck counts archived Dreams where they now live (spec-one-chain-per-station CAP-11) | 1 | 1 |
| **E34** | Herald cites the deck how-to, not the retiring intake stub (spec-one-chain-per-station CAP-11) | 1 | 1 |
| **E35** | Phase 4+5 of the deferral burn-down: herald's open medium and low deferrals | 2 | 2 |
| **E36** | The CI live demo retires to the archive once a ship records itself locally | 1 | 1 |
| **E37** | The host's Django pages load without herald installed | 1 | 1 |
| **E38** | django-herald passes the lint gate | 1 | 1 |
| **E39** | The dossier shows which CI surfaces are not live (spec-pyforge-herald CAP-59) | 1 | 1 |
| **E40** | The docs site and the herald pages share one menu (spec-pyforge-herald CAP-58) | 1 | 1 |
| **E41** | Pages hygiene before the rework (fix under spec-pyforge-herald CAP-52 and CAP-44) | 1 | 1 |
| **E42** | The Pages site shows the fleet and the guild, and builds for any host without a flag (spec-pyforge-herald CAP-60) | 4 | 4 |
| **E43** | One generator renders the whole Pages site (spec-pyforge-herald CAP-61) | 7 | 7 |
| **E44** | Every docs page renders its body and its links resolve (fix under spec-pyforge-herald CAP-52) | 1 | 1 |
| **E45** | Herald's built-site tests install docs-site first, in preflight and CI (fix under spec-pyforge-herald CAP-61) | 1 | 1 |
| **E46** | The herald PRD's FR arrows name the capabilities the Spec carries (chore under spec-one-chain-per-station CAP-5) | 1 | 1 |
| **E47** | The herald Spec's capability text is whole again (chore under spec-one-chain-per-station CAP-5 amended, CAP-3) | 1 | 1 |
| **E48** | The archived herald Dreams live in one archive home (chore under spec-one-chain-per-station:CAP-11) | 1 | 1 |
| **E49** | The absorbed herald Spec folders live in one archive home (chore under spec-one-chain-per-station:CAP-11) | 1 | 1 |
| **E50** | The herald Spec says what is true (spec-pyforge-herald CAP-62) | 4 | 0 |
| **E51** | The dossier's figures are counted and its cutover claims are bound to the ledgers (spec-pyforge-herald CAP-46) | 2 | 0 |
| **E52** | Herald's suite and package stand as an oracle a second root can run (relay of spec-pyforge-steward:CAP-175) | 2 | 0 |
| **Total** | | **160** | **152** |


---

## Epic 1: Foundation — package spine & transport

### Story 1.1: Package scaffold for pyforge herald
**Status:** done  ·  **Ledger key:** `1-1-package-scaffold-for-pyforge-herald`

### Story 1.2: Transport port primary mcp client adapter the transport spike
**Status:** done  ·  **Ledger key:** `1-2-transport-port-primary-mcp-client-adapter-the-transport-spike`

### Story 1.3: Fallback transport adapter
**Status:** done  ·  **Ledger key:** `1-3-fallback-transport-adapter`

### Story 1.4: Bridge core skeleton state errors determinism boundary
**Status:** done  ·  **Ledger key:** `1-4-bridge-core-skeleton-state-errors-determinism-boundary`

### Story 1.5: Registry module readme design project
**Status:** done  ·  **Ledger key:** `1-5-registry-module-readme-design-project`

### Story 1.6: Herald deck seed slug
**Status:** done  ·  **Ledger key:** `1-6-herald-deck-seed-slug`


---

## Epic 2: Deck pull — prototype, marp, bundle

### Story 2.1: Herald deck pull slug prototype pull with etag short circuit
**Status:** done  ·  **Ledger key:** `2-1-herald-deck-pull-slug-prototype-pull-with-etag-short-circuit`

### Story 2.2: Commit opt in
**Status:** done  ·  **Ledger key:** `2-2-commit-opt-in`

### Story 2.3: Marp source pull
**Status:** done  ·  **Ledger key:** `2-3-marp-source-pull`

### Story 2.4: Standalone bundle pull
**Status:** done  ·  **Ledger key:** `2-4-standalone-bundle-pull`


---

## Epic 3: Deck status & stale-mirror detection

### Story 3.1: Herald deck status slug
**Status:** done  ·  **Ledger key:** `3-1-herald-deck-status-slug`

### Story 3.2: Stale hand mirror detection
**Status:** done  ·  **Ledger key:** `3-2-stale-hand-mirror-detection`


---

## Epic 4: Watch — poll, backoff, halt

### Story 4.1: Poll loop with quiescence debounce
**Status:** done  ·  **Ledger key:** `4-1-poll-loop-with-quiescence-debounce`

### Story 4.2: Idle backoff
**Status:** done  ·  **Ledger key:** `4-2-idle-backoff`

### Story 4.3: Halt on auth error
**Status:** done  ·  **Ledger key:** `4-3-halt-on-auth-error`


---

## Epic 5: Export push-back

### Story 5.1: Push regenerated exports with etag guard
**Status:** done  ·  **Ledger key:** `5-1-push-regenerated-exports-with-etag-guard`

### Story 5.2: Conflict refusal on export push
**Status:** done  ·  **Ledger key:** `5-2-conflict-refusal-on-export-push`


---

## Epic 6: Foundation — CLI architecture & shared infrastructure

### Story 6.1: Implement Herald CLI Dispatcher
**Status:** done  ·  **Ledger key:** `6-1-implement-herald-cli-dispatcher`

### Story 6.2: Implement Shared Argument Conventions
**Status:** done  ·  **Ledger key:** `6-2-implement-shared-argument-conventions`

### Story 6.3: Implement CLI Authentication & Authorization
**Status:** done  ·  **Ledger key:** `6-3-implement-cli-authentication-authorization`

### Story 6.4: Implement Evidence Link Validation Protocol (Shared Infrastructure)
**Status:** done  ·  **Ledger key:** `6-4-implement-evidence-link-validation-protocol-shared-infrastructure`

### Story 6.5: CLI Help & First-Day Usability (Inline)
**Status:** done  ·  **Ledger key:** `6-5-cli-help-first-day-usability-inline`


---

## Epic 7: Foundation — web surface

### Story 7.1: Design & Implement Web Layout (Header, Tabs, Sidebar, Responsive)
**Status:** done  ·  **Ledger key:** `7-1-design-implement-web-layout-header-tabs-sidebar-responsive`

### Story 7.2: Implement Web Tooltips & Inline Help
**Status:** done  ·  **Ledger key:** `7-2-implement-web-tooltips-inline-help`


---

## Epic 8: Moment 2 — progress visibility

### Story 8.1: Implement Progress Data Model & Database Schema
**Status:** done  ·  **Ledger key:** `8-1-implement-progress-data-model-database-schema`

### Story 8.2: Implement On-Ship Webhook & Weekly Cron Automation
**Status:** done  ·  **Ledger key:** `8-2-implement-on-ship-webhook-weekly-cron-automation`

### Story 8.3: Implement Progress CLI (`herald progress` subcommand)
**Status:** done  ·  **Ledger key:** `8-3-implement-progress-cli-herald-progress-subcommand`

### Story 8.4: Implement Progress Web Tab
**Status:** done  ·  **Ledger key:** `8-4-implement-progress-web-tab`


---

## Epic 9: Moment 3 — success proclamation

### Story 9.1: Implement Claim Data Model & Database Schema
**Status:** done  ·  **Ledger key:** `9-1-implement-claim-data-model-database-schema`

### Story 9.2: Implement Auto-Extract & Operator Review Gate
**Status:** done  ·  **Ledger key:** `9-2-implement-auto-extract-operator-review-gate`

### Story 9.3: Implement Success CLI
**Status:** done  ·  **Ledger key:** `9-3-implement-success-cli`

### Story 9.4: Implement Success Web Archive
**Status:** done  ·  **Ledger key:** `9-4-implement-success-web-archive`

### Story 9.5: Implement Evidence Validation (Sync + Async)
**Status:** done  ·  **Ledger key:** `9-5-implement-evidence-validation-sync-async`


---

## Epic 10: Moment 4 — operations notices

### Story 10.1: Notice Data Model & Archive Storage
**Status:** done  ·  **Ledger key:** `10-1-notice-data-model-archive-storage`

### Story 10.2: Notice Authoring Workflow (CLI)
**Status:** done  ·  **Ledger key:** `10-2-notice-authoring-workflow-cli`

### Story 10.3: Notice Archive & Redirects
**Status:** done  ·  **Ledger key:** `10-3-notice-archive-redirects`

### Story 10.4: Notice CLI
**Status:** done  ·  **Ledger key:** `10-4-notice-cli`

### Story 10.5: Operations Web Tab
**Status:** done  ·  **Ledger key:** `10-5-operations-web-tab`

### Story 10.6: Notice Lifecycle
**Status:** done  ·  **Ledger key:** `10-6-notice-lifecycle`


---

## Epic 11: Integration testing & automation reliability

### Story 11.1: Integration Testing (CLI + Web + Automation)
**Status:** done  ·  **Ledger key:** `11-1-integration-testing-cli-web-automation`

### Story 11.2: Automation Reliability
**Status:** done  ·  **Ledger key:** `11-2-automation-reliability`

### Story 11.3: Evidence Linking (Cross-Moment)
**Status:** done  ·  **Ledger key:** `11-3-evidence-linking-cross-moment`

### Story 11.4: Performance Testing
**Status:** done  ·  **Ledger key:** `11-4-performance-testing`


---

## Epic 12: Documentation & operator experience

### Story 12.1: CLI Runbooks & Troubleshooting
**Status:** done  ·  **Ledger key:** `12-1-cli-runbooks-troubleshooting`

### Story 12.2: Web Surface UX Guide
**Status:** done  ·  **Ledger key:** `12-2-web-surface-ux-guide`

### Story 12.3: Operator Runbook
**Status:** done  ·  **Ledger key:** `12-3-operator-runbook`

### Story 12.4: Automation Troubleshooting Guide
**Status:** done  ·  **Ledger key:** `12-4-automation-troubleshooting-guide`

## Epic 13: The live backend — a ship records itself

**Value delivered.** The full-spec version of Moments 2-4 the 2026-08-08 pivot deferred: a
real database, a webhook endpoint CI calls, and scheduled jobs — so an unrecorded ship stops
being indistinguishable from no ship. Decomposes `spec-herald-moments-2-4-live-backend`.
**Operator go: 2026-08-10, in-session** ("herald live-backend"), answering the Spec's own
leading question (is there real pull?) — the prior session's queue record is corroborating,
not load-bearing.

**Two Spec constraints this epic must not lose** (both dropped by an earlier draft and
restored on blind review):
1. **The concurrency prerequisite is real and first.** Every shipped storage module inherits
   `state.py`'s unlocked whole-file read-modify-write (DW-1-4-2): two writers silently drop
   an update. That is a live bug the moment ANY second writer exists — including this epic's
   own webhook. S-13.1 is a hard prerequisite, not a nicety.
2. **The serverless intermediates come first, or their skip is justified in writing.** The
   Spec names cheaper steps (`herald snapshot`, telemetry-derived defaults, locking +
   hook-triggered CLI) and says the full backend "should not be built ahead of them without
   new justification". S-13.2 carries that decision as its first AC.

**Cross-station dependency:** hosting adopts Steward's pattern (decided 2026-08-09) —
`spec-secure-live-dashboards`, decomposed as steward Epic 9. S-13.4's webhook rides that
pattern's trust boundary; it depends on `steward:S-9.1`.

### Story 13.1: The state layer survives a second writer
**Type:** foundation • **Effort:** M • **Deps:** none • **FR/AD:** LB-prereq (Spec Constraint 1)
**Surface:** `src/pyforge/herald/state.py`, `progress.py`, `claims.py`, `notices.py`, tests
**Given** two concurrent writers **Then** no update is silently lost — the unlocked
whole-file read-modify-write is replaced by a real locking/transactional layer, proven by a
concurrency test that fails against today's code. **First AC: the recorded SQLite-vs-per-file
`fcntl` decision** (the Spec's open question, resolved here). **PREREQUISITE for 13.2-13.5.**

### Story 13.2: The serverless-intermediate decision, recorded
**Type:** decision • **Effort:** S • **Deps:** S-13.1 • **FR/AD:** Spec Constraint 2
**Surface:** the Spec's memlog + this epic
**Given** the Spec's named cheaper steps (`herald snapshot`, telemetry-derived defaults,
hook-triggered CLI) **Then** each is either built here or its skip carries written
justification measured against the full backend's cost — the Spec forbids building ahead of
them silently. No further story dispatches until this decision is recorded.

### Story 13.3: DB-backed storage behind the existing seam, with migrations
**Type:** feature • **Effort:** L • **Deps:** S-13.2 • **FR/AD:** LB-1
**Surface:** `src/pyforge/herald/{progress,claims,notices}.py`, new storage module, migrations
**Given** the three local file stores **Then** the database carries the same
Progress/Claims/Notice schemas behind the existing pure function seam — CLI/web-tab contract
unchanged in shape, notices' git-tracked markdown stays the durable copy, **and migrations
ship with it** (LB-1's clause an earlier draft dropped).

### Story 13.4: The webhook endpoint CI calls
**Type:** feature • **Effort:** L • **Deps:** S-13.3, steward:S-9.1 • **FR/AD:** LB-2
**Surface:** new endpoint module, HMAC verification, retry/backoff, operator alerts
**Given** a merge or PR-close **Then** `/api/herald/webhooks/on-ship` and `on-pr-close`
create the records the CLI verbs create today, with HMAC verification, retry/backoff and
operator-alert delivery. **First AC records WHICH CI system and events trigger it** (the
Spec's second open question). Rides Steward's identity/trust boundary — never a bespoke one.

### Story 13.5: The scheduler enforces what was displayed
**Type:** feature • **Effort:** M • **Deps:** S-13.3 • **FR/AD:** LB-3
**Surface:** scheduled-job module + config
**Given** the 7-day evidence-staleness window **Then** the weekly aggregation and evidence
revalidation actually run on schedule rather than being operator-remembered.

### Story 13.6: A ship records itself, end to end
**Type:** feature • **Effort:** M • **Deps:** S-13.4, S-13.5 • **FR/AD:** LB-2 + LB-3 composed
**Given** a real merge on a station **Then** progress and a success-claim draft exist with no
human action, demonstrated live — the Dream's whole point, proven rather than asserted.

---

## Epic 14: A deck is proven to look right

**Value delivered.** Closes the recorded "render gates prove the page RUNS, never that it
LOOKS right" gap for Herald's entire deck pipeline: after this epic, one command against any
built deck yields a PNG per slide, a contact sheet, and a gate-id-keyed machine-readable
report — evidence a human or LLM reviewer actually looks at instead of trusting "the build
didn't crash." Decomposes `spec-deck-visual-qa`
(`planning-artifacts/specs/spec-deck-visual-qa/SPEC.md`).

**Decomposition choice: CAP-3 stays its own story, first — not folded into CAP-1.** The
report interface is the seam BOTH v1 gates and the three parked `.pptx`-contingent gates
(`check_xml`, `check_typst_safety`, `audit_overflow`) register into; folding it into the
render gate's story would make the placeholder scan (and every later gate) depend on that
gate's internals instead of an interface, and would leave CAP-3's own success criterion — a
stub gate id added with zero schema change — unverifiable until story two. It is also where
the Spec's entrypoint-placement open question must be resolved before either gate has
anywhere to register. With the seam first, the two gate stories are independent (both dep
only S-14.1) and one-story-per-CAP holds cleanly.

**Spec constraints this epic must not lose:** report-only — the QA step never mutates deck
sources and never rebuilds; runs against Herald's EXISTING HTML/React pipeline with zero
dependency on the pptx Dreams (CAP-3 only reserves the parked gates' slot in the report);
headless-only default; no new headless-browser dependency — playwright-python is already
pinned in the pixi envs.

### Story 14.1: Gate report interface
**Type:** foundation • **Effort:** S • **Deps:** none • **FR/AD:** CAP-3
**Surface:** new `src/pyforge/herald/deck_qa.py` (report schema + gate registry + entrypoint), `cli.py`, tests
**Given** N registered gates **Then** one machine-readable report keyed by gate id (gate →
status → per-slide findings → paths to reviewer-facing artifacts) that round-trips — parse it
back, address each gate's findings by id — and a stub third gate id registers with no change
to the report schema, the entrypoint, or any consumer: the slot the three parked
`.pptx`-contingent gates fill later. **First AC: the recorded entrypoint-placement decision**
(`herald deck qa <slug>` on the Epic-6 CLI dispatcher vs a standalone per-deck `scripts/`
step alongside `extract-slides.mjs` — the Spec's first open question, resolved here).

### Story 14.2: Headless render gate
**Type:** feature • **Effort:** M • **Deps:** S-14.1 • **FR/AD:** CAP-1
**Surface:** render gate in `src/pyforge/herald/deck_qa.py`, tests; verification target `presentations/agentic-sdlc/`
**Given** any built deck **Then** headless Chromium (playwright-python, already in the pixi
envs — no new dependency) drives every per-slide `#/<n>` URL-hash route `manifest.json`
names, screenshots the native 1920×1080 frame, and emits one PNG per slide (named by slide
index/id) plus one contact sheet into the S-14.1 report. Against
`presentations/agentic-sdlc/` (45 slides): exactly one PNG per manifest entry plus the sheet,
and a reviewer can spot a broken slide from the sheet alone; a slide that renders badly still
yields its PNG — the run reports, never aborts, never mutates deck sources. **First AC: the
recorded serve-mode decision** (built `dist/` opened as `file://` vs a throwaway local static
server — the Spec's second open question, resolved by spiking hash-routing under headless
Chromium against the real deck).

### Story 14.3: Image slot scan
**Type:** feature • **Effort:** S • **Deps:** S-14.1 • **FR/AD:** CAP-2
**Surface:** placeholder gate in `src/pyforge/herald/deck_qa.py`, tests; verification target `presentations/agentic-sdlc/`
**Given** a deck's sources and extracted slides **Then** slides shipping with unfilled image
slots are flagged in BOTH spellings — `<image-slot placeholder="…">` in prototype/fragment
sources AND the dashed `.image-slot` placeholder `<div>` the extractor converts them to —
registered as a second real gate id in the S-14.1 report, proving the multi-gate report shape
with more than a stub. Against `presentations/agentic-sdlc/` today it flags exactly slide 40
("In action"), whose three `<image-slot>` panels are documented as deliberately unfilled — a
live true positive; a deck with every slot filled reports clean. Explicitly NOT the source
org's PowerPoint-specific "Click to add"/Lorem-ipsum regex.

## Epic 15: Editable decks — the PowerPoint-native pipeline

**Spec binding.** Decomposes `spec-pptx-deck-generation` CAP-1 + `spec-pptx-custom-shapes`
CAP-1 — UNPARKED 2026-08-22: Marp inadequacy proven (shipped exports are background-image
slides, zero text runs) AND the operator named the audience (the 21-station deck program
delivered to stakeholders who edit). Sibling-org blueprint = pattern only, unlicensed.
Coexists with the HTML/Marp pipeline; never replaces it.

### Story 15.1: Template-parse-then-fill produces a genuinely editable deck
**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pptx-deck-generation CAP-1
**Given** a .potx/.pptx template (own-template question resolved here with a dated entry)
**Then** it parses once into a `spec.json` machine contract, an agent's
`content_plan.json` fills placeholders mechanically — raw OOXML never hand-written — and
an existing station deck renders to a .pptx whose every text run edits cleanly in
PowerPoint (round-trip proven).

### Story 15.2: Dense content renders as shapes that fit
**Type:** feature • **Effort:** M • **Deps:** S-15.1 • **FR/AD:** spec-pptx-custom-shapes CAP-1, spec-pptx-deck-generation CAP-2 (owned-by cross-reference per that Spec's own CAP-2 declaration)
**Given** content no placeholder anticipates **Then** card/metric-box/table/section-label
calls render editable objects into 15.1's decks with Pillow real-font-measured autofit
(wrap, shrink, orphan rebalancing) — the densest six-act appendix slide fits, measured
not guessed.

---

## Canopy obligations (2026-08-24)

Herald station boundaries under the Canopy (`spec-pyforge-unifying-strategy`, steward-owned).
Epics 1–15 are **complete**. Do **not** mint herald Epics 16+ that duplicate steward Epics
18–30.

**Five-tier symmetry.** Herald's CLI tier is shipped (`pyforge-herald` / `herald` verbs).
Remaining tiers are steward-owned: **Epic 19** (portal), **Epic 21** (service face / MCP +
supervisor), **Epic 22** (`pyforge herald …` dispatch), **Epic 29** (SKF domain skill +
Agent-Herald persona). Herald integrates at hooks — it does not re-spec those tiers here.

**Uniform URL.** Herald's Lane 2 portal mounts at **`/stations/herald/`** under the single host
session — no station-specific origin, no extra public port.

**Naming triple.** Distribution **`django-herald`**, module **`django_herald_<app>`**, app label
**`herald_<app>`** (reusable-app convention; additional apps are siblings; existing models never
move between apps).

**Chrome.** Portals mount **`django-pyforge`** shared chrome only — no second app switcher, no
duplicated Modernist shell, no herald-only header fork.

**Service face.** Herald capabilities surface through **`POST /stations/herald/mcp`** on the host
ASGI (steward **Epic 21.4**) — **no** standalone `:8006` FastAPI, **no** `services/` microservice,
**no** second public port. Existing transport/MCP bridge code migrates to the Canopy pattern; it
is not duplicated.

**CLI.** The **`herald`** entry point remains authoritative; **`pyforge herald …`** dispatch is
steward **Epic 22** — herald does not fork a second grammar.

**Domain skill & persona.** SKF compiles the domain skill from **`pyforge-herald`** (steward
**Epic 29.1**); **Agent-Herald** consults that skill and acts only through FR-13 grammar + FR-11
MCP (steward **Epic 29.2**).

**Web surfaces — two lanes, not confused.** Herald's Moments UI (Epics 7–10, static JSON
snapshot) is the **framework-neutral secure-dashboard adopter** that motivated
`spec-secure-live-dashboards` — role isolation and audit ride **`pyforge.steward.dashboard`**
(CAP-7). Herald **does not** adopt Vizro (Lane 3). Lane 1 Guildhall/Wagtail is **not** Herald's
(`spec-pyforge-herald/SPEC.md` non-goal: owning the console); steward **Epic 20** owns the front
door. Portal projection of Moments data is steward **Epic 19**, not a herald Epic 16+.

**Shipped work stands.** Epics 1–15 (deck bridge, CLI, Moments 2–4, live backend, deck QA, PPTX
pipeline) remain **done**. Canopy integration is additive — no rollback of shipped herald stories.

## Operating-model obligations (2026-08-24)

Estate-wide bind from Unifying Strategy Grounding (hooks/plugins principle + Q1–Q8)
and steward `sprint-change-proposal-2026-08-24-operating-model.md` (**§6 revisited**).
**Hooks and plugins (canopy:AD-21):** as far as possible every layer is replaceable —
the process owns hook specifications; a plugin implements or replaces a layer without
a fork. Kedro
[architecture overview](https://docs.kedro.org/en/stable/getting-started/architecture_overview/)
*names* the split; it does not require this station to be a Kedro project. Warden owns
PR-gate hook specs (Q8). This station owns its process hooks.

**Always / Never (every station):**
- Five-tier completeness is the **03** shape. 01/02 stay spec+script or spec+skill.
- Guildhall / switcher must not tile `work_class` 01 or 02 as a station.
- Golden Path: humans, CI, and agents invoke the same Pixi task names.
- CloudEvents: `spec_id` + git sha + SBOM purl; Jira optional; never fail for a missing key.
- Path B = Agent Canopy + this station's persona. Tachyon = production LLM provider adapter.
- Lane 2 = HTMX; station compute = FastAPI. No station-local DRF JSON:API on the portal.
- Design station processes as hook specs + plugins (canopy:AD-21). Do not fork a process to swap a vendor.
- **Never** a competing PR quality-gate verdict. Quality scanners register as **Warden plugins**.
- Scorecard measures are unpublished (human + agent + team; draft later). Do not optimize to invented metrics.

**Herald-local:** Deck/export format plugins (Marp, PPTX, .dc.html) are station hooks (Story **16.1**). Publish/export success is not a Warden verdict. Lane 1 CMS remains steward-owned.

**Pointers:** `change-history/sprint-change-proposal-2026-08-24-operating-model.md`;
`change-history/sprint-change-proposal-2026-08-24-hook-specs.md`;
steward `sprint-change-proposal-2026-08-24-hook-specs.md`; `DW-OM-2026-08-24`.

## Epic 16: Exporter hook spec

**FR-45.** Deps: steward S-32.1.

### Story 16.1: Extract deck/export format plugins
As a herald operator,
I want Marp, PPTX, and `.dc.html` as exporter plugins on the shared contract,
So that adding an export format does not fork herald.

**Type:** feature • **Effort:** M • **Deps:** steward S-32.1 • **FR/AD:** FR-45 • canopy:AD-21
**Given** today's exporters **When** the hook spec lands **Then** they are the default plugins
**And** export success is not published as a PR quality-gate verdict

## Epic 17: Herald owns its skill, persona, and one portal job

Does **not** copy Canopy 18–30. Lane 1 CMS remains steward.

### Story 17.1: SKF domain skill and BMAD persona for herald
As an autonomous agent,
I want a herald SKF skill from `pyforge-herald/` and a `bmad-agent-herald` persona,
So that Path B uses CAP-5 grammar and CAP-4 MCP only.

**Type:** feature • **Effort:** L • **Deps:** S-16.1 • **FR/AD:** canopy FR-37, FR-38 • canopy:AD-17
**Given** steward 29 proved the shape **When** this story completes **Then** SKF compiles from `src/shared/packages/pyforge-herald/` if missing
**And** the persona uses only `pyforge herald …` and `POST /stations/herald/mcp`

### Story 17.2: First portal slice — deck status for one slug
As a herald operator,
I want `/stations/herald/` to show `herald deck status` for one slug,
So that stale-mirror state is visible in HTMX without leaving the host.

**Type:** feature • **Effort:** M • **Deps:** S-17.1 • **FR/AD:** canopy FR-10 • canopy:AD-7
**Given** an authenticated herald-role session **When** the operator opens `/stations/herald/` **Then** one slug's status renders via PortalClient only
**And** no raw HTTP, no `pyforge.*` under `src/platform/`, no chrome copy

## Epic 18: Herald renders, announces and slides with the suite

**Spec binding.** The herald-side relays of `spec-bmad-suite-lifecycle` (Dream
`docs/dreams/bmad-suite-lifecycle.md`, 2026-09-06): the manticore studio (CAP-5), the
`bmad-os-changelog` / `-social` release comms and labs' `slides-generator` (CAP-3, CAP-6).
**HARD boundaries:** the studio is a separate root — this repo's `_bmad/` is never touched by a
render (lifecycle spine AD-3); `.mp4` and render intermediates are gitignored build artifacts;
steward 46.6 / 46.2 / 46.5 provision first; Path B grammar stays `pyforge herald …`.

### Story 18.1: The first station video renders from Herald's studio
**Type:** feature • **Effort:** M • **Deps:** — (after steward 46.6 — cross-station: ledger `blocked`, AD-10) • **FR/AD:** spec-bmad-suite-lifecycle CAP-5 • AD-3 • `docs/dreams/herald-pitch.md` (narration scenes)
**Surface:** the studio root read from `PYFORGE_STUDIO_ROOT` (default `~/pyforge-studio/`, AD-3 — the register cell cites it), `presentations/<station>/` speaker notes (read), `bmad-agent-herald` (a hand-off note: "open a session in `$PYFORGE_STUDIO_ROOT`; run `mc-*` there" — never a route, `mc-*` never live in the repo tree), a `herald deck …` verb or documented studio invocation
**Given** the provisioned studio **When** one station deck's speaker notes are handed to `mc-braindump → mc-script → mc-cut → mc-package` **Then** one `<station>.mp4` renders in the studio, is gitignored, this repo's `_bmad/` checksum is unchanged, and the register row records the render date and the four approval gates walked

### Story 18.2: Release comms go through `bmad-os-changelog` and `-social`
**Type:** feature • **Effort:** S • **Deps:** — (after steward 46.2 — cross-station: ledger `blocked`, AD-10) • **FR/AD:** spec-bmad-suite-lifecycle CAP-3 • AD-2
**Surface:** `.claude/skills/bmad-agent-herald/SKILL.md` (routing), the register § 2 row (one AGENTS.md pointer line only, AD-2/AD-11), `herald notice` / `success` inputs, `adoption-register.md` § 2 rows
**Given** the two skills installed **When** the herald persona routes release notes to `bmad-os-changelog` and the social variant to `bmad-os-changelog-social` feeding `herald notice` **Then** one release (the next suite refresh) has its note produced through them, the register names herald as sole wielder, and CLAUDE.md is untouched

### Story 18.3: `slides-generator` is herald-wielded
**Type:** docs • **Effort:** XS • **Deps:** — (after steward 46.5 — cross-station: ledger `blocked`, AD-10) • **FR/AD:** spec-bmad-suite-lifecycle CAP-6 • AD-2 • `docs/how-to/presentation-deck.md` (the deck pipeline it must not fork)
**Surface:** `.claude/skills/bmad-agent-herald/SKILL.md`, `adoption-register.md` § 2 row, `AGENTS.md` block
**Given** the labs skill installed by name **When** the herald persona routes quick slide drafts to `slides-generator` while the Claude-Design deck pipeline stays the deck source of record **Then** the register names herald as sole wielder and the routing line states the boundary (draft only; never a deck head)


## Epic 19: Herald in effect (fleet readiness 2026-09-09)

**Spec binding.** The herald satellites of the **realization gate** — a capability is in effect
when its named success criterion is exercised in the running estate, not when its story merges
(`spec-pyforge-unifying-strategy`; fleet-readiness decision batch 2026-09-09, row **C6**). The
2026-09-09 readiness pass found three of Herald's five Dreams `done` in the ledger and never
exercised: Epic 13's live backend has never run green, Epic 14's deck-QA gate is called by
nothing, and Epic 15's pptx pipeline has never rendered a real station deck. This epic is their
single vessel; steward **Epic 49** carries one index row pointing here, and nothing in this epic
is re-implemented under steward. **HARD boundaries:** no new capability is built — every story
turns on something that already ships; the effect test is Story 49.2's, *"has a caller outside
its own test file"*; `herald-live-demo.yml` stays disabled (a green run against a
`runner.temp` store is not the success signal); no second console, no extra public port.

**Re-scoped 2026-10-10 (operator ruling: "go with option 1, local host").** Story 19.2's host and
store are this machine's local stack (`pyforge-foundry-full-stack`, PostgreSQL 17, loopback only),
no longer `foundry-side`. It stays `blocked` on the steward story that closes DW-13-6-1
(`86-1-deploy-perimeter-renders-the-asgi-application-it-is-given`), which adds `--asgi-application` to `steward deploy perimeter`. When
19.2 lands, this epic closes and steward's index row 49.11 flips to `done` (steward's key, per the
ruling). The HARD boundaries above hold unchanged.

**Gate cleared 2026-10-10.** Steward Story 86.1 landed (PR #2056, merge `7d8ab99e88`, an ancestor of `origin/main`),
and steward's ledger reads it `done`, so Story 19.2 moved `blocked -> backlog` under the ruling's pre-authorisation; its
spec is `ready-for-dev`. The workflow boundary above binds this epic's stories only: once 19.2 lands, Epic 36
(Story 36.1) archives `herald-live-demo.yml` (operator ruling 2026-10-10, "Archive after 19.2").

**Re-scoped again 2026-10-10, later (operator ruling: "Via the sidecar (Recommended)").** The full-stack env cannot run
the host (steward Story 87.2 is retired), and the image env cannot hold herald (`mcp >=2.2.0` against langflow-base's
`mcp <2.0.0`). Story 19.2's host is now the platform host from `platform-dev`, with herald's webhook in the mcp-host
sidecar and the host forwarding to it, both on loopback. It is `blocked` again, on steward Story 87.3
(`87-3-the-host-forwards-herald-s-webhooks-to-the-mcp-host-sidecar`), and flips `blocked -> backlog` once 87.3 is
`done` on main. The HARD boundaries above hold: the sidecar is steward's existing mcp-host process, not a herald
process, and its port is loopback, not public.

### Story 19.1: The webhook routes move onto the station API seam
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** `spec-herald-moments-2-4-live-backend` LB-2 • `spec-pyforge-unifying-strategy` SPEC.md:497 (Always: station routes are `/stations/<name>/api/v<N>/`) • batch row C11
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook.py` (`ON_SHIP_PATH` / `ON_PR_CLOSE_PATH`, `:183-184`), `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook_host.py`, `src/platform/config/station_api.py` (herald v1 registration beside warden, `:146`), `.github/workflows/herald-live-demo.yml` (caller paths only), herald's CI-caller documentation
**Given** `webhook.ON_SHIP_PATH = "/api/herald/webhooks/on-ship"` and `ON_PR_CLOSE_PATH = "/api/herald/webhooks/on-pr-close"`, which sit on the bare `/api/` namespace the platform FastAPI seam owns — `config/asgi.py:149-150` routes every `/api/*` path to `fastapi_application`, and only `_STATION_API_RE` paths are diverted to a station sub-app (`config/asgi.py:132-144`, `config/station_api.py:24-32`) — **When** the literals are re-pointed onto `/stations/herald/api/v1/webhooks/{on-ship,on-pr-close}` and herald v1 is registered on the seam beside warden **Then** a request to the new path reaches `webhook_host:application` rather than the platform stub, the HMAC verification path is unchanged, every caller (workflow, runbook, CLI doc) names the new path, and a test asserts the bare `/api/herald/...` form is no longer served
**And** the change is contract-visible: the Spec's `surface:` block and `docs/` callers move in the same PR, because fixing this later means changing a documented CI-caller contract

### Story 19.2: One real ship records itself against a persistent store
**Type:** feature • **Effort:** M • **Deps:** S-19.1 • **FR/AD:** `spec-pyforge-herald` CAP-38 (← `spec-herald-moments-2-4-live-backend` LB-2) / CAP-39 (← LB-3) • Epic 13's success signal • batch rows C6, C11 • AD-14 and AD-13/AD-17 as built, unchanged • cross-project gate: the steward story that closes DW-13-6-1 (`86-1-deploy-perimeter-renders-the-asgi-application-it-is-given`) must be `done` on main. The ledger key stays `blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local). The 2026-10-10 ruling pre-authorises exactly that flip: "flip 19.2 blocked -> backlog when the steward story that closes DW-13-6-1 is done on main" (flipped 2026-10-10: 86.1 landed as PR #2056, merge `7d8ab99e88`, and steward's row reads `done`) • cross-project gate (2026-10-10, later): steward Story 87.3 (`87-3-the-host-forwards-herald-s-webhooks-to-the-mcp-host-sidecar`) must be `done` on main; the key is `blocked` again and flips `blocked -> backlog` once, under the same rule • flag: none (pre-rule spec, `flag-pre-rule` warn)

**Re-scoped 2026-10-10 (operator ruling, chosen option verbatim: "go with option 1, local host").** The ruling: "Mint a small steward fix that adds `--asgi-application` to `deploy perimeter`. Then re-scope herald 19.2 so its host and store are this machine's local stack: `pyforge-foundry-full-stack` with PostgreSQL 17. No public endpoint, nothing outside the repo. Herald Epic 19 then closes, and 49.11 flips to done." This supersedes the 2026-09-09 `foundry-side` parking (batch row C11) for this story. The story spec records the decisions and their reasons:
- **The host** is the platform's one ASGI host, `config.asgi:application`. It runs under daphne from `pyforge-foundry-full-stack`, bound to `127.0.0.1`, and its Django database is the env's local PostgreSQL 17. It is started from the `ExecStart` line that `steward deploy perimeter --asgi-application config.asgi:application` renders, and herald's routes reach it through Story 19.1's seam. It is not a standalone herald process: AGENTS.md § Policy says no `:800x` process tree, and AD-14 as built says no bespoke Herald perimeter. The rendered nginx edge config is not installed.
- **The store** is SQLite at `<primary checkout>/.herald/herald.db` (`HERALD_REPO_ROOT`). `db.py` is `sqlite3` only, and the spine closed the database choice as "SQLite, not PostgreSQL". A PostgreSQL backend for herald would be a new capability.
- **The secret** is generated locally into the ignored `.herald/webhook.env` (mode `0600`) and is never committed.
- **One real ship** is a real story landing on `origin/main`. A local caller (pixi task `herald-ship-local`) derives it with `pyforge.core.landing_evidence`, signs it, and delivers it to the loopback host as `on-ship` and `on-pr-close`.
- **`herald-live-demo.yml`** stays disabled and unchanged by this story *(amended 2026-10-10 from "byte-unchanged": a `bump-pixi-version` run on `main` rewrites its three registered pins, which is not this story's change; Story 36.1 archives the file after this story lands)*. It is governed by doctor's `doctor:CAP-77` catalog and test, the pixi version registry and the workflow inventories, and its `runner.temp` store can never be the proof.

**Re-scoped again 2026-10-10, later (operator ruling, chosen option verbatim: "Via the sidecar (Recommended)").** The ruling: "Mint a steward story: mcp-host env gains pyforge-herald; the sidecar mounts herald's webhook ASGI; the host forwards /stations/herald/api/v1/webhooks/* to MCP_HOST_SIDECAR_BASE_URL like MCP. 19.2's proof runs host + sidecar locally (loopback). 87.1 stays (host never imports herald); 87.2's full-stack composition can be dropped." So:
- **The host** is still the platform's one ASGI host, rendered by `steward deploy perimeter --asgi-application config.asgi:application`, but it runs from `platform-dev` (Langflow, PostgreSQL 17, no herald). With `MCP_HOST_SIDECAR_BASE_URL=http://127.0.0.1:8090` and `pyforge.steward.herald_webhook_sidecar` ON (dev), it forwards `/stations/herald/api/v1/webhooks/*` to the sidecar.
- **The sidecar** is steward's mcp-host process (`pixi run --frozen -e mcp-host mcp-host-serve`, `127.0.0.1:8090`). Herald's webhook, its HMAC check and its store run there, with `HERALD_REPO_ROOT` and `.herald/webhook.env` in its environment.
- **The caller** posts to the host's loopback URL. The restart in the proof restarts both processes.
- **The gate** is steward Story 87.3, which ships the env, the sidecar route, the forward and the flag.

**Surface:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/`: a new local-caller module (the pixi task's entry). `webhook.py`, `webhook_host.py`, `station_api.py`, `db.py` and `scheduler.py` are exercised, not changed.
- `src/shared/packages/pyforge-herald/tests/unit/test_local_ship.py` (new) and `tests/unit/test_webhook_live_smoke.py` (a restart case, opt-in `HERALD_LIVE_WEBHOOK=1`).
- `src/platform/tests/test_station_api_host_dispatch.py`: a signed `201` through the host, closing 19.1's deferred finding.
- `pixi.toml`: the `herald-ship-local` task in `[feature.pyforge-herald.tasks]`. `environment.yaml` is regenerated in the same PR.
- `docs/how-to/run-herald-live-backend-locally.md` (new), `docs/how-to/README.md`, `docs/map.yaml` (owner herald) and `docs/MAP.md`, plus herald's `docs/cli-runbooks.md` and `docs/automation-troubleshooting.md`.
- Operator-side, never committed: `.herald/webhook.env`, `.herald/herald.db`, `.herald/perimeter/` and `.herald/live-host/`. The tracked proof is `spec-pyforge-herald/live-host-proof-<date>.md`.

**Given** Epic 13 closed 6/6 `done` and a ship has never recorded itself. `herald-live-demo.yml` is `disabled_manually` (checked through the Actions API on 2026-10-10): 769 runs, last on 2026-08-24, the last 100 all failures, its 524 `success` runs no-op pushes with every delivery step skipped. Its store is a `runner.temp` database discarded with the job.
**When** the steward story that closes DW-13-6-1 has landed, and `herald-ship-local` delivers one real landing from `origin/main` to the host rendered by `steward deploy perimeter --asgi-application config.asgi:application`, running from `platform-dev` with PostgreSQL 17 and forwarding herald's webhooks to the mcp-host sidecar (`mcp-host-serve`), both bound to loopback *(re-scoped 2026-10-10, later; was `pyforge-foundry-full-stack`)*
**Then** `on-ship` and `on-pr-close` both return `201`. After the host and the sidecar are stopped and started again:
- `herald progress <station> --json` (run from the primary checkout) shows the Progress record;
- `herald success --repo-root <primary checkout> get <claim_id>` shows the draft claim;
- re-delivering the same `on-pr-close` returns the same `claim_id`, and exactly one claim exists for it;
- `herald scheduler run --json` against the same store aggregates at least one record.

**And** the store resolves under the primary checkout's ignored `.herald/` (never `.worktrees/`, `/tmp` or `runner.temp`). `.herald/webhook.env` is `0600`, and the secret appears in no tracked file. The port is bound to `127.0.0.1` only. The run is transcribed into `spec-pyforge-herald/live-host-proof-<date>.md` and cited by the completion note. `herald-live-demo.yml` reads `disabled_manually` and is unchanged by this story (`git diff origin/main...HEAD` is empty). `pyforge-herald-test`, the platform dispatch test and the docs checks pass.
**And** on landing, `epic-19` closes. Steward's `49-11-index-herald-realization-gate-effect-stories` is steward's to flip, per the ruling; herald never writes it. The PRD records one residual: FR-7.1's "CI notifies Herald" half stays open, because a loopback host has no public endpoint for CI to call, so the one human act is running the caller.

### Story 19.3: The deck-QA gate gets a caller
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** `spec-deck-visual-qa` CAP-1..3 (Epic 14: 14.1/14.2/14.3, all `done`) • batch row C6
**Surface:** `pixi.toml` (a `deck-qa` task in the `local-recipes` or `pyforge-herald` feature), `docs/how-to/presentation-deck.md` § verify checklist, optionally `.github/workflows/` (a deck lane), `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_qa.py` (unchanged — this story adds no gate)
**Given** `herald deck qa <slug>` works (`cli.py:331-341` / `:764-765` / `:982-995`; `deck_qa.py`, 665 lines) and nothing calls it — no pixi task (`pixi.toml` names `deck_qa` only in a playwright dependency comment), no CI job, and `docs/how-to/presentation-deck.md`'s verify checklist is still entirely run-shaped, which is the exact gap the Spec was written to close — **When** a pixi task invokes the gate and `presentation-deck.md`'s verify checklist names it as a step **Then** one existing deck (`presentations/agentic-sdlc/`) is run through the gate, its report is produced under `.herald/deck-qa/<slug>/`, and the gate has at least one caller outside its own test file
**And** the gate's verdict is advisory or blocking by explicit choice recorded in the story — never blocking by accident, and never a second PR gate

### Story 19.4: One real station deck renders through the pptx pipeline
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** `spec-pptx-deck-generation` CAP-1 • `spec-pptx-custom-shapes` CAP-1 (Epic 15: 15.1/15.2, both `done`) • batch row C6
**Surface:** a first real `content_plan.json` (none exists anywhere in the tree today), `src/shared/packages/pyforge-herald/src/pyforge/herald/pptx_pipeline.py` (unchanged — this story adds no pipeline), `presentations/<station>/src/pptx/`, `docs/how-to/presentation-deck.md` (the pptx step, if it earns one)
**Given** `pptx_pipeline.py` (1057 lines) ships `extract_spec` / `fill_template` and the shape API (`add_card` / `add_metric_box` / `add_table` / `add_section_label` + Pillow `fit_text` autofit) behind `herald deck pptx-spec` / `pptx-fill` (`cli.py:342-386`), while every `.pptx` under `presentations/*/src/pptx/` is a dated Marp export from 2026-07/08 and no `content_plan.json` exists — **When** one station deck is authored as a `content_plan.json` and filled through the pipeline against the committed interim template (`templates/pyforge-deck-template.pptx`) **Then** the resulting `.pptx` opens with real, editable text runs (not background-image slides), at least one dense slide exercises the shape API, and the file is the pipeline's output rather than a Marp export
**And** the deck follows the canonical six-act framework with the Warden standalone deck as the shape exemplar; a PyForge-branded `.potx` stays deferred work reachable by a `--template` flag, not a blocker for this story

## Epic 20: The deck family stays current (spec-deck-family-currency)

**Spec binding.** `spec-deck-family-currency` CAP-1..5 (herald; Dream `docs/dreams/deck-family-currency.md`,
`specified` 2026-09-13). Every `presentations/pyforge-*/project/<Persona> Infographic standalone.html` is
re-derived to one codified standard from a per-deck fact ledger, pushed byte-exact to its Design project, and
made checkable for staleness. Measured 2026-09-13: eleven of fourteen posters are the 2026-07-24/25
six-section stubs; the deep ones quote July's tooling and fleet (marshal: `bmad-method 6.10.0`, "128/333
fleet-wide"). **HARD boundaries (Spec constraints):** facts come from tracked ledgers and manifests, never a
prior poster or memory — no number ships without a `facts.yaml` row; never restrict size at authoring; the
standalone leads this epic (dated exception to trio lockstep — head and Infographic Deck marked "standalone
ahead"); repo-side authoring with a DesignSync `localPath` push, no Design-chat authoring or polish; one PR
per deck with the `maintenance` label; four worktree agents per wave, physical paths, never `bmad-switch`;
the facts check is advisory (exit 0), never a second gate. **Standard:** the Spec companion
`infographic-standard.md` — Unifying Strategy is the structure/acts/length reference, Warden the
density/visual-form reference. Wave A = 20.3–20.10; Wave B = 20.11–20.12; 20.13 closes the bridge view.

### Story 20.1: The standard has one home and the deck spec points to it
**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** `spec-deck-family-currency` CAP-1
**Surface:** `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-deck-family-currency/infographic-standard.md` (the home — unchanged by this story), `docs/how-to/presentation-deck.md` (§ *Artifact dependency tree* "Exemplar for form" sentence; the verify checklist), `presentations/README.md` (pointer line)
**Given** the standard lives in `infographic-standard.md` while `presentation-deck.md` still names "the warden family" as the sole form exemplar and its verify checklist is run-shaped and never names a floor — **When** the deck spec's editing-surfaces section and verify checklist point at the standard and name its floors (six act bands, ≥ 18 sections, ≥ 3 inline SVGs, ≥ 90 KB, every fact a ledger row, full-page PNG reviewed) — **Then** a reader of `presentation-deck.md` reaches the standard in one hop and no second copy of the floors exists anywhere in the tree
**And** the legacy `docs/specs/` tier gains a pointer only — never a second standard

### Story 20.2: `deck-facts` derives a per-deck fact ledger and checks a poster against it
**Type:** feature • **Effort:** M • **Deps:** S-20.1 • **FR/AD:** `spec-deck-family-currency` CAP-2, CAP-5 • companion `facts-ledger.md`
**Surface:** `scripts/deck_facts.py` (new; the `scripts/deck_export.py` precedent — one script, one pixi task), `pixi.toml` (`[feature.local-recipes.tasks.deck-facts]`), `presentations/pyforge-*/facts.yaml` (first derivations for the ten decks), `docs/how-to/presentation-deck.md` (one line naming the task)
**Given** no poster cites a source for any number it shows and nothing detects poster staleness — **When** `pixi run -e local-recipes deck-facts <slug>` emits `presentations/<slug>/facts.yaml` per `facts-ledger.md` (sprint ledgers through the real `parse_sprint_status`, versions from `pyproject.toml` and `_bmad/_config/manifest.yaml`, CAP counts from `SPEC.md`, counts from `bmad-groundtruth`, CLI verbs from the station's subparsers, test counts from `pytest --collect-only` in the station's own env) and `deck-facts <slug> --check` tokenizes the poster and reports unresolved tokens, drifted rows and unshown rows — **Then** re-deriving on an unchanged tree is byte-identical, a mutated ledger value is named by `--check`, and the marshal poster's known-stale claims (`6.10.0`, `0.9.0`, `128/333`, `4/27`) are each reported on the first run
**And** the check always exits 0 and never joins `detectors` / `detectors-ci` as a gate — advisory by construction

### Story 20.3: PyForge Atlas poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-atlas/project/PyForge Atlas Infographic standalone.html`, `presentations/pyforge-atlas/facts.yaml`, `presentations/pyforge-atlas/README.md` (sync ledger) • Design project `2acb0575-9997-442b-bb0e-6207d78f6648`
**Given** the poster is a 2026-07-24 stub (15,678 B / 6 sections / 0 acts / 0 SVG) — **When** it is authored repo-side to `infographic-standard.md` from `facts.yaml` (six act bands, ≥ 18 sections, ≥ 3 inline SVGs, ≥ 90 KB, every count/version/status/date a ledger row), rendered headless to a full-page PNG and reviewed, pushed to the Design project through DesignSync `finalize_plan` → `write_files` (`localPath`), and read back — **Then** the README ledger carries the measured values against the floors, the Design etag and byte count, the render date and page height, and "standalone ahead" for the head and Infographic Deck; `deck-facts pyforge-atlas --check` reports every token resolved
**And** the PR carries the `maintenance` label, touches only this deck's folder, and is one of at most four in flight for the wave
### Story 20.4: PyForge Doctor poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-doctor/project/PyForge Doctor Infographic standalone.html`, `presentations/pyforge-doctor/facts.yaml`, `presentations/pyforge-doctor/README.md` • Design project `46dbbdea-6f8d-45c6-9309-15d1f297beeb`
**Given** the poster today measures 14,419 B / 5 / 0 / 0 — **When / Then / And** exactly as Story 20.3, for PyForge Doctor
### Story 20.5: PyForge Herald poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-herald/project/PyForge Herald Infographic standalone.html`, `presentations/pyforge-herald/facts.yaml`, `presentations/pyforge-herald/README.md` • Design project `ff879a32-9741-4cf5-948f-d67040481d24`
**Given** the poster today measures 16,720 B / 6 / 0 / 0 — **When / Then / And** exactly as Story 20.3, for PyForge Herald
### Story 20.6: PyForge Marshal poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-marshal/project/PyForge Marshal Infographic standalone.html`, `presentations/pyforge-marshal/facts.yaml`, `presentations/pyforge-marshal/README.md` • Design project `ad84d4f6-c292-42c8-98bf-ede78a567773`
**Given** the poster today measures 91,340 B / 19 / 6 / 3 — six-act already; every stat is a July 2026 claim — **When / Then / And** exactly as Story 20.3, for PyForge Marshal
### Story 20.7: PyForge Mason poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-mason/project/PyForge Mason Infographic standalone.html`, `presentations/pyforge-mason/facts.yaml`, `presentations/pyforge-mason/README.md` • Design project `a7a2c3b1-5718-49fa-8c90-71d44d57eae9`
**Given** the poster today measures 14,404 B / 6 / 0 / 0 — **When / Then / And** exactly as Story 20.3, for PyForge Mason
### Story 20.8: PyForge Scribe poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-scribe/project/PyForge Scribe Infographic standalone.html`, `presentations/pyforge-scribe/facts.yaml`, `presentations/pyforge-scribe/README.md` • Design project `a1e42dac-7cee-438b-9acc-2523985b5253`
**Given** the poster today measures 15,978 B / 6 / 0 / 0 — **When / Then / And** exactly as Story 20.3, for PyForge Scribe
### Story 20.9: PyForge Steward poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-steward/project/PyForge Steward Infographic standalone.html`, `presentations/pyforge-steward/facts.yaml`, `presentations/pyforge-steward/README.md` • Design project `573d6554-0095-4126-b13f-cd537279ff8a`
**Given** the poster today measures 14,475 B / 6 / 0 / 0 — **When / Then / And** exactly as Story 20.3, for PyForge Steward
### Story 20.10: Warden poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave A
**Surface:** `presentations/pyforge-warden/project/Warden Infographic standalone.html`, `presentations/pyforge-warden/facts.yaml`, `presentations/pyforge-warden/README.md` • Design project `100ca8cc-8daa-409a-8564-1f8d79c579d2`
**Given** the poster today measures 411,764 B / 18 / 0 acts / 15 SVG — the visual reference: keep its form, add the six-act arc, re-derive every stat — **When / Then / And** exactly as Story 20.3, for Warden
### Story 20.11: PyForge Genesis poster rebuilt to the standard from its ledger
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave B
**Surface:** `presentations/pyforge-genesis/project/PyForge Genesis Infographic standalone.html`, `presentations/pyforge-genesis/facts.yaml`, `presentations/pyforge-genesis/README.md` • Design project `6af4c28d-d510-4e9b-b788-6c0e5d651183`
**Given** the poster today measures 47,877 B / 9 sections / 0 acts / 0 SVG and carries the Charter's guild-wide facts (eight Smiths, the Dream count, fleet totals) — **When / Then / And** exactly as Story 20.3, for the Genesis (Charter) deck; guild-wide facts come from `docs/governance/guild-roster.json`, `docs/dreams/*.md` frontmatter and `fleet-picture`

### Story 20.12: The Canopy poster re-derived and its Design project created
**Type:** feature • **Effort:** M • **Deps:** S-20.1, S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-3, CAP-4 • Wave B • requires the claude-design MCP connected
**Surface:** `presentations/pyforge-unifying-strategy/project/PyForge Unifying Strategy Infographic standalone.html`, `presentations/pyforge-unifying-strategy/facts.yaml`, `presentations/pyforge-unifying-strategy/README.md` (`## Design project` section written in the canonical two-line shape via `registry.register`)
**Given** the poster is the structure reference (128,783 B / 21 sections / 6 acts / 9 SVG) yet quotes 2026-08-26 facts ("CAP-1..18 closed", "40/40 five-tier") and has no Design project — **When** its facts are re-derived from `spec-pyforge-unifying-strategy/SPEC.md` and steward's ledger, a Design project "PyForge Unifying Strategy deck" is created through the claude-design MCP `create_project` bound to Modernist `fbc1d6c8-b35f-4df6-9044-a64d2675427b` per the bridge seed protocol (`finalize_plan`, `create_support_js`, `copy_files` `deck-stage.js` from the marshal pilot), and the poster is pushed and read back — **Then** the README carries the project id, etag and measured values, and `herald deck status pyforge-unifying-strategy` reports it linked
**And** the structure reference's arc and section order are preserved — this story changes facts and the mirror, not the shape

### Story 20.13: The bridge sees the family — `herald deck status` reports all ten linked
**Type:** fix • **Effort:** S • **Deps:** S-20.3–S-20.12 • **FR/AD:** `spec-deck-family-currency` CAP-4 • `spec-pyforge-herald` HER-3 (status)
**Surface:** `presentations/pyforge-*/README.md` (`## Design project` sections normalized to the canonical two-line shape through `registry.register`), the `.herald/bridge-state.json` bootstrap (gitignored — its derivation documented in `docs/how-to/presentation-deck.md`), and `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py` only if `_status_for_slug` is found not to read the README registry fallback
**Given** `herald deck status --repo-root .` reported all fifteen decks `linked: false` on 2026-09-13 because no bridge state exists and every README section predates the canonical shape (DW-1-5-1) — **When** the ten README sections are registered canonically and the state is bootstrapped from them — **Then** `herald deck status` lists the ten PyForge-branded decks `linked: true` with their project ids, and a fresh clone reproduces that answer from the READMEs alone
**And** no second registry is invented — the README section stays the human-readable record and `bridge-state.json` the operational one, exactly as `registry.py` and `state.py` already divide them

### Story 20.14: `deck-facts --refresh` rewrites stale marked literals from the ledger
**Type:** feature • **Effort:** S • **Deps:** S-20.2 • **FR/AD:** `spec-deck-family-currency` CAP-6 (minted 2026-09-13 from the Wave A round-1 landing)
**Surface:** `scripts/deck_facts.py` (`--refresh`), `tests/scripts/test_deck_facts.py`, `docs/how-to/presentation-deck.md` (one line in the poster sub-step)
**Given** the four round-1 posters landed and their own landings moved the fleet and station counts they print (`848/878` → `852/878`, herald `69/81` → `73/81`), so `deck-facts <slug> --check` reads `mismatch` on those marks the moment the reconcile merged — detected by CAP-5, repairable only by hand — **When** `deck-facts <slug> --refresh` re-derives the ledger and rewrites each `data-fact` mark whose text differs from its row, choosing the replacement by the old literal's shape (the row's `value`, or the `shown_as` variant at the same index, keeping a leading `v`) — **Then** the poster is byte-identical outside the rewritten spans, `--check` reports 0 `mismatch` for every rewritten mark, each rewrite is printed as `refreshed  <id>  "<old>" -> "<new>"`, nested marks and marks with no row are printed as `skipped` with the reason, and the exit code is 0
**And** the verb never touches prose, unmarked tokens, `facts.yaml` rows it did not derive, or any other file; a `--with-tests` flag combines as for derive so a poster that prints `tests_collected` keeps its row

## Epic 21: The whole deck family moves together (spec-deck-family-lockstep)

**Spec binding.** `spec-deck-family-lockstep` CAP-1..6 (herald; Dream `docs/dreams/deck-family-lockstep.md`). CAP-6 added 2026-09-16, found live dispatching Story 21.4 (Story 21.12).
Epic 20 made one surface of ten decks true; this epic finishes the rest. Measured on main at Epic 20's
closeout (2026-09-13): every deck README says its head and Infographic Deck are **"standalone ahead"**;
the heads are 14–48 KB against posters of 112–295 KB; every marp source and both PPTX per deck are
dated 2026-07/08; four chain decks never entered the wave (15–19 KB stubs, no `facts.yaml`, registry
sections `registry.read` cannot parse); `herald deck status` sees 10 of 15. **HARD boundaries (Spec
constraints):** derive, never re-author — the head's body *is* the standalone's body, so a transform
replaces the divergence rather than re-checking it; the marked-fact contract and the three hazards
`--refresh` cannot cover stay in force; never restrict size at authoring; one PR per deck with the
`maintenance` label; worktrees and physical paths, never `bmad-switch` in a parallel agent; checks stay
advisory; no new engine and no change to `deck_export.py`'s semantics. **Order:** 21.1–21.3 are tooling
every later story leans on; 21.4–21.5 sweep the ten; 21.6–21.9 are the four chain decks (independent,
four agents); 21.10–21.11 close the registry and the Design proof.

### Story 21.1: `deck-trio` derives the Infographic head from the standalone
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** `spec-deck-family-lockstep` CAP-1
**Surface:** `scripts/deck_trio.py` (new), `pixi.toml` (a `deck-trio` task), `tests/scripts/test_deck_trio.py`, `docs/how-to/presentation-deck.md` (§ *Artifact dependency tree* — the head becomes derived)
**Given** the trio's own definition says the standalone is the head's body with no `x-dc` wrapper and its styles moved into `<head>` (`presentation-deck.md` § *Artifact dependency tree*), while on main the two have diverged by 100 KB and a README flag ("standalone ahead") tracks the fact by hand — **When** `deck-trio <slug> --head` transforms the current standalone into `project/<Persona> - Infographic.dc.html` (wrap the body in `<x-dc>`, move the `<style>` block into `<helmet>`, add the `support.js` script tag and the `data-dc-script` block with a `$preview` sized to the measured page) — **Then** the head's body is byte-identical to the standalone's modulo those three mechanical differences, it renders, and a second run changes nothing
**And** the verb refuses rather than guesses when the standalone is missing or its `<head>` style block cannot be located, and it never edits the standalone

### Story 21.2: `deck-trio` derives the Infographic Deck from the standalone
**Type:** feature • **Effort:** M • **Deps:** S-21.1 • **FR/AD:** `spec-deck-family-lockstep` CAP-1
**Surface:** `scripts/deck_trio.py` (`--deck`), `tests/scripts/test_deck_trio.py`, `docs/how-to/presentation-deck.md`
**Given** the Infographic Deck is defined as "the same sections re-laid as 1920×1080 slides" and today's copies are the July stubs — **When** `deck-trio <slug> --deck` emits `project/<Persona> - Infographic Deck.dc.html` with one `<section data-label>` per numbered section of the standalone plus the act bands as section dividers, honouring the prototype contract the extractor reads — **Then** the slide count equals the standalone's numbered-section count plus its act bands, every slide carries a `data-label`, the file renders, and a second run changes nothing
**And** no content is invented: a section that will not fit a slide is split mechanically, never summarised

### Story 21.3: `deck-facts` refreshes every marked surface, not just the poster
**Type:** feature • **Effort:** M • **Deps:** S-21.1, S-21.2 • **FR/AD:** `spec-deck-family-lockstep` CAP-2
**Surface:** `scripts/deck_facts.py` (surface discovery for `--check` / `--refresh`), `tests/scripts/test_deck_facts.py`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-deck-family-currency/facts-ledger.md` (the sweep's definition)
**Given** `--refresh` walks only `project/<Persona> Infographic standalone.html`, so a ledger move leaves the head, Infographic Deck, exec summary and marp sources stale and unreported — **When** both verbs walk every marked surface of the deck and report per surface — **Then** one `--refresh` after a tracked ledger changes leaves every surface at 0 `mismatch`, `--check` names the surface on every finding, and a deck whose extra surfaces carry no marks behaves exactly as today
**And** the `unvisited` cross-check and every skip reason apply per surface, so no surface can be silently missed
**And** *(absorbed 2026-09-14 from the folded Story 23.4 — `spec-design-sync-loop` CAP-4)* `--refresh` reports each literal it overrode **together with the value it replaced**, so a number a human retyped in Design and then lost to the ledger is visible in the run output, never silent

### Story 21.4: The ten decks' trios re-derived, refreshed and pushed
**Type:** feature • **Effort:** L • **Deps:** S-21.1, S-21.2, S-21.3 • **FR/AD:** CAP-1, CAP-2
**Surface:** `presentations/pyforge-*/project/*- Infographic.dc.html`, `*- Infographic Deck.dc.html`, `presentations/pyforge-*/README.md` (the "standalone ahead" note retires)
**Given** ten READMEs carry a "standalone ahead" flag that exists only because the surfaces diverged — **When** `deck-trio` re-derives both surfaces for each of the ten and `deck-facts --refresh` brings their marks current, each pushed to its Design project and read back — **Then** every head and Infographic Deck matches its standalone, every surface reports 0 `mismatch`, each README records the new etags, and **no README says "standalone ahead"**
**And** each deck lands as its own PR with the `maintenance` label, at most four in flight
**Note (2026-09-14):** this is a one-time sweep of the ten using 21.1–21.3 plus `herald deck push` and the CAP-4 read-back. If `spec-design-sync-loop` Story 23.8 (`herald deck sync-all`) lands first, this story is satisfied by the loop's first real run over the ten — the acceptance criteria stand either way; only the hands change.
**Outcome (2026-09-17):** Push + read-back leg complete, resuming after Story 21.12 fixed the `mcp` 2.2.0 transport symbol drift that had blocked it (verified live: `resolve_design_credential()` now succeeds). `herald deck push`'s own CLI verb only covers the CAP-5 marp-regenerated export, not these `project/` trio files, so the push used `pyforge.herald.transport.mcp_transport.McpTransport` directly (`finalize_plan` → `write_files`, inline `data` — `local_path` is not implemented server-side today). Pushed the Infographic head for all ten decks, and the Infographic Deck for the six where `deck-trio --deck` succeeds (doctor, genesis, mason, scribe, steward, warden); read every pushed file back and proved it byte-identical (SHA-256 compare for the nine decks under the 256 KiB `read_file` cap; `render_preview` → curl → strip-harness for pyforge-warden, whose files exceed it — this also surfaced a new SDK finding: `read_file` offset/limit paging silently corrupts a file when a very long single line straddles a page boundary, recorded in pyforge-warden's README). All ten READMEs got a new dated Ledger entry with the new etags, and no README says "standalone ahead" any more (verified by grep across all ten). **Partial by design, not a gap:** DW-4 (`_bmad-output/implementation-artifacts/deferred-work.md`, still `open`, re-verified live for all four) blocks `deck-trio --deck` for atlas/herald/marshal/unifying-strategy — their pre-existing, stale Infographic Deck stubs were left untouched (not pushed, not regressed); this is pre-existing poster non-conformance, out of this story's own Code Map, unchanged by this session. Landed as ten separate PRs (one per deck, `maintenance`-labeled), all left open for operator review — not merged by the agent: #1394 (atlas), #1395 (doctor), #1396 (genesis), #1397 (herald), #1398 (marshal), #1399 (mason), #1400 (scribe), #1401 (steward), #1402 (unifying-strategy), #1403 (warden). Story status set to `in-review` (Tier-3 `implementation-artifacts/sprint-status.yaml` is a shared symlink outside this worktree and could not be edited directly; the tracked `sprint-status-ledger.yaml` twin was hand-set to match instead).

### Story 21.5: The exec summaries and the export set follow the same ledger
**Type:** feature • **Effort:** L • **Deps:** S-21.3 • **FR/AD:** CAP-3
**Surface:** `presentations/pyforge-*/project/*- Executive Summary.dc.html`, `presentations/pyforge-*/src/marp/*`, `presentations/pyforge-*/src/pptx/*`
**Given** every exec summary and marp source is dated 2026-07/08 and both PPTX derive from them, so the Standard export set is stale in every format — **When** the exec summary and marp sources are brought to the current ledger with marked facts and `deck-export <slug>` regenerates the standalone HTML and both PPTX — **Then** all six companions per deck are current and dated the rebuild day, and `deck-facts <slug> --check` reports the exec summary and marp surfaces clean
**And** the derived artifacts are regenerated, never hand-edited — the rule `deck_export.py`'s own docstring states

### Story 21.6: unity-data-stack rebuilt to the standard
**Type:** feature • **Effort:** M • **Deps:** S-21.3 • **FR/AD:** CAP-4 • Wave C
**Surface:** `presentations/unity-data-stack/project/Unity Data Stack Infographic standalone.html`, `presentations/unity-data-stack/facts.yaml`, `presentations/unity-data-stack/README.md` • Design project `0494e2b0-7132-43b7-8ff2-4b4b42fa8384`
**Given** an 18,588 B July stub with 7 sections, no act bands, no inline diagram and no fact ledger, for a chain whose Spec lives under `pyforge-atlas` — **When** it is rebuilt to `infographic-standard.md` from a derived `facts.yaml` (the chain's own Spec, Dream and the tracked ledgers; a chain deck has no station package, so package and CLI rows are absent by design) — **Then** it meets every floor, reports 0 unmarked / 0 mismatch, renders clean at 1240 px, and is pushed and read back byte-identical
**And** facts with no derivable row are enumerated by name rather than guessed

### Story 21.7: wasm-analytics-stack rebuilt to the standard
**Type:** feature • **Effort:** M • **Deps:** S-21.3 • **FR/AD:** CAP-4 • Wave C
**Surface:** `presentations/wasm-analytics-stack/{project/Wasm Analytics Stack Infographic standalone.html,facts.yaml,README.md}` • Design project `45c841c6-e807-4fee-a92a-f8e89cb890b4`
**Given** an 18,713 B July stub (6 sections, 0 acts, 0 SVG, no ledger) — **When / Then / And** exactly as Story 21.6, for the Wasm analytics chain

### Story 21.8: deckcraft rebuilt to the standard
**Type:** feature • **Effort:** M • **Deps:** S-21.3 • **FR/AD:** CAP-4 • Wave C
**Surface:** `presentations/deckcraft/{project/Deckcraft Infographic standalone.html,facts.yaml,README.md}` • Design project `59c42e9c-7c90-431d-adae-b0021dd3f727`
**Given** a 15,774 B July stub (6 sections, 0 acts, 0 SVG, no ledger) for the chain that is Herald's own editable-PPTX engine — **When / Then / And** exactly as Story 21.6, for deckcraft

### Story 21.9: presenton-pixi-image rebuilt to the standard
**Type:** feature • **Effort:** M • **Deps:** S-21.3 • **FR/AD:** CAP-4 • Wave C
**Surface:** `presentations/presenton-pixi-image/{project/Presenton Conda-Native Infographic standalone.html,facts.yaml,README.md}` • Design project `c824a332-8e43-4b17-bf84-f38307085289`
**Given** a 19,028 B July stub (7 sections, 0 acts, 0 SVG, no ledger) for Mason's air-gapped Presenton chain — **When / Then / And** exactly as Story 21.6, for presenton-pixi-image

### Story 21.10: The registry sees all fourteen decks
**Type:** fix • **Effort:** S • **Deps:** S-21.6, S-21.7, S-21.8, S-21.9 • **FR/AD:** CAP-4
**Surface:** `presentations/{unity-data-stack,wasm-analytics-stack,deckcraft,presenton-pixi-image}/README.md`, the `.herald/bridge-state.json` bootstrap documented in `docs/how-to/presentation-deck.md`
**Given** Story 20.13 registered the ten PyForge decks and left the four chain decks unlinked with sections `registry.read` cannot parse (it raises on deckcraft's 24-line body) — **When** each is re-registered through `registry.register` with history preserved under `### Provenance`, and the bootstrap is re-run — **Then** `herald deck status --repo-root .` reports **all fourteen** decks linked with their project ids, and a fresh clone reproduces it from the READMEs alone
**And** ~~`agentic-sdlc` stays unlinked by design (BMAD-branded, no poster in `project/`)~~ — **superseded 2026-09-14** by the operator's `design-sync-loop` scope ruling (*every* presentation project gets a twin and a registry section): `agentic-sdlc` is registered by `spec-design-sync-loop` Story 23.2, so this story leaves it untouched rather than declaring it unlinked by design

### Story 21.11: One deck proves the Design loop end to end
**Type:** feature • **Effort:** M • **Deps:** S-21.4 • **FR/AD:** CAP-5
**Surface:** one deck's `project/` artifacts, its `README.md` ledger, `docs/how-to/presentation-deck.md` (§ *The MCP bridge* — the worked pull)
**Given** every push this far has been repo→Design, so the bridge's editing half is unexercised on current content and no rebuilt deck carries a Design-side improvement — **When** one deck is opened in Claude Design, visually improved there by a human, and pulled back byte-exact (`render_preview` → curl → strip the `data-omelette-injected` harness and the blank line the serve layer inserts after `<head>`) — **Then** git holds the improved bytes, the read-back is byte-identical, the README records the etag and the date, and `deck-facts <slug> --check` still reports 0 `mismatch` (the visual pass must not break a mark)
**And** the pull is the closing act: no Design-side edit is complete until git holds it

### Story 21.12: The transport speaks the `mcp` SDK it actually has pinned
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** CAP-6
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/transport/mcp_transport.py`, `src/shared/packages/pyforge-herald/pyproject.toml`, `pixi.toml`
**Given** `pyforge-herald`'s pixi environment resolves `mcp==2.2.0`, which renamed `mcp.client.streamable_http.streamablehttp_client` to `streamable_http_client`, while `mcp_transport.py:641` (Story 1.2, 2026-08-07) still imports the retired name and `pyproject.toml`'s own floor (`mcp>=1.28.1`) never anticipated the rename — so `herald deck push`/`pull`/`watch` die on `ImportError` before any credential or network check, blocking Story 21.4's and 21.6–21.9's push+read-back leg and all of `spec-design-sync-loop`'s Epic 23 — **When** the transport imports whichever streamable-HTTP client symbol the pinned `mcp` SDK actually exports, and `pyproject.toml`'s floor is bumped to agree with `pixi.toml`'s environment pin — **Then** the reproducer import no longer fails, a real `herald deck push` against a live Design project round-trips (push, then read back byte-identical), and `deck-facts <slug> --check` reports 0 `mismatch` afterward
**And** confined to this module — atlas's parallel `mcp` 2.x usage is untouched (verified no shared symbol use), no change to `resolve_design_credential` or the fallback transport (FR-22/Story 1.3) unless the fix's own shape requires it

## Platform floor addendum — 2026-09-07

Every story in this epic set builds and tests against **Python 3.14 only**.
`pyforge-herald`'s `requires-python` was raised `>=3.12` -> `>=3.14` by marshal Story 32.2
(`spec-fleet-consistency-standard` CAP-5) to match the interpreter the workspace actually
installs. No story's acceptance criteria change; recorded here so a future story is not
written against a 3.12 assumption the estate cannot produce.

## Epic 22: The public Pages root is one dossier (spec-pyforge-pages)

**Spec binding.** `spec-pyforge-pages` CAP-1..5 (herald; Dream `docs/dreams/pyforge-pages.md`,
`specified` 2026-09-13). The PyForge dossier lives in `docsite/content/dossier.yml`; Pages,
the gallery, and the Claude Artifact build are renders. Kedro-Viz stays at `/kedro-viz/`.
One `deploy-pages` caller. After steward 54.5, python-foundry re-derives this surface —
it is kernel cargo, not a 44.4 fold. **HARD boundaries:** never a second Pages deploy;
`build.py` never blanket-`rmtree`s `docs/dashboard/`; `environment.yaml` stays
byte-identical; verify is advisory in CI; `maintenance` label; not Lane 1.

### Story 22.1: The dossier is the source and Pages is a render
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** `spec-pyforge-pages` CAP-1..5
**Surface:** `docsite/**` (new), `pixi.toml` (`[feature.site]` + `site` environment), `.github/workflows/dashboard.yml` (build into `docs/dashboard/`), `.gitignore` (owned outputs), `docs/dashboard/index.html` (replaced by the landing render)
**Given** Pages publishes `docs/dashboard/` as Kedro-Viz plus a retired Guildhall landing, and the dossier exists only as a published artifact — **When** the rebased `pyforge-pages` bundle lands (`docsite/` + `feature.site` + `dashboard.yml` build step) — **Then** `pixi run -e site site-check` is green, `pixi project export conda-environment -e build` leaves `environment.yaml` unchanged, Kedro-Viz remains at `/kedro-viz/`, and `dashboard.yml` is still the only `deploy-pages` caller
**And** the PR carries the `maintenance` label; `verify_claims.py` is advisory in CI (`continue-on-error`); foundry lists this surface as rebuild cargo after 54.5 with the same CAP-N


## Epic 23: The Design sync loop — one command keeps every twin and its family true (spec-design-sync-loop)

**Spec binding.** `spec-design-sync-loop` CAP-1..8 (herald; Dream `docs/dreams/design-sync-loop.md`,
`specified` 2026-09-14). Minted the afternoon the second manual CAP-6 sweep landed (PR #1361) from the
operator's four requirements and four rulings, all recorded on the Dream: presentations *and* design
systems in scope, two retired projects excluded by name; **Design wins, then the ledger re-applies**;
PowerPoints both ways per deck (Marp-derived default, `.potx`-filled where declared); the dossier site
extended with a family page per deck, run on demand from a session.

**Re-scoped the same evening (operator, "duplicate functionality between Herald's epics and stories")
from eight stories to six.** Read against the code, four of the first eight re-described verbs the
kernel already ships or stories Epic 21 already holds: `herald deck pull` *is* Design-wins (etag
short-circuit, otherwise Design's bytes overwrite local, never a merge) and `herald deck watch` is its
continuous form; `herald deck push` already pushes the standalone poster changed-only by content hash;
`deck-facts --refresh` over every marked surface is Story 21.3. So: **23.3 and 23.4 are folded** (holes
kept, not renumbered — the repo's "reserved hole" precedent) — 23.3's `--all` sweep and overwritten-edit
report live in 23.8, 23.4's override report is an AC on 21.3; **23.5 narrows** to the `.potx` path and
the derived-file stamps (the Marp path is 21.5); **23.6 narrows** to what `deck push` lacks — the binary
PPTX push Story 5.1 deferred and the read-back proof as a verb. Every remaining story is a delta over
something that exists, named in its Given. **HARD boundaries (Spec constraints):** git is the archive
of record and the source of facts — `facts.yaml` is never pulled; binds-never-re-mints — the loop
*calls* `deck-facts`, `deck-export`, `deck-trio`, the kernel's bridge verbs, DesignSync and
`docsite/build.py`; one Pages deployment; session-run and therefore idempotent; measure the artifact,
never the container; exclusions by name with a reason, never by heuristic. **Order:** 21.1 → 21.2 →
21.3 first (tooling, serial); then 23.1 ∥ 23.2 beside 21.5; then 23.5 / 23.6 / 23.7; 23.8 last — its
first real run over the ten *is* Story 21.4.

### Story 23.1: The account is enumerated and reconciled against the registry
**Type:** feature • **Effort:** M • **Deps:** S-21.10 • **FR/AD:** `spec-design-sync-loop` CAP-1
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/registry.py` (exclusion + design-system entries), `.../herald/state.py`, `.../herald/cli.py` (`deck status` gains the account view), `presentations/README.md` (the registry's exclusion list), tests.
**Given** `list_projects` returns the account in pages of 20 and `herald deck status` only knows what a README registry section names, so `PyForge six-quarter roadmap`, `LLM Knowledge Bases`, `Agentic AI SLDC deck`, the two retired projects and the three design systems are invisible to the bridge **When** the loop enumerates every project the login returns (paging), classifies each as presentation / design system / excluded-by-name, and reconciles the set against the registry **Then** `herald deck status` lists every project the account returns with `linked` / `mirrored` / `excluded (<reason>)` / `untwinned`, and no project is absent from the report
**And** `REMOVED-PyForge Unifying Strategy` and `Local recipes repository connection` are excluded by name in `presentations/README.md` with their recorded reasons — never by a name heuristic

### Story 23.2: Every presentation has a local twin; design systems are mirrored as libraries
**Type:** feature • **Effort:** M • **Deps:** S-23.1 • **FR/AD:** `spec-design-sync-loop` CAP-2
**Surface:** `presentations/agentic-sdlc/README.md` (registry section), `presentations/six-quarter-roadmap/**` (new twin), `presentations/llm-knowledge-bases/**` (new twin), `presentations/_design-systems/{modernist,broadsheet,nocturne}/**` (new mirrors), `herald deck seed`/`pull` as needed, tests.
**Given** `agentic-sdlc` has a Design project but no registry section, two presentation projects have no twin at all, and the three design systems the decks bind to exist only in Design **When** each presentation gets a `presentations/<slug>/` twin with its prototype pulled byte-exact and a machine-owned registry section, and each design system is pulled byte-exact to `presentations/_design-systems/<name>/` **Then** the fourteen decks, `agentic-sdlc`, `six-quarter-roadmap` and `llm-knowledge-bases` all resolve through `registry.read`, the three mirrors match Design byte-for-byte, and a second pull writes nothing
**And** no deck glob (`presentations/pyforge-*/…`, the four chain decks) matches the design-system home, so no currency check, trio derivation or Pages page picks them up

**Story 23.3 — folded 2026-09-14 (reserved hole; do not renumber).**
`herald deck pull` already takes Design's bytes wholesale when the etag moved and `herald deck watch`
does it continuously; what this story would have added — the `--all` sweep over every twin and the
report line naming a repo-side edit that Design had not seen and was overwritten — lives in Story 23.8.
CAP-3 in the Spec is narrowed to that delta.

**Story 23.4 — folded 2026-09-14 (reserved hole; do not renumber).**
Re-deriving `facts.yaml` at the current tree and running `deck-facts --refresh` over every marked
surface after a pull is Story 21.3 plus currency CAP-6; the one new requirement — report each overridden
literal with the value it replaced — is now an acceptance criterion on 21.3. CAP-4 in the Spec is
narrowed to that delta.

> **Re-keyed 2026-09-17** (`rekey-2026-09-17.md`): the four surviving stories were renumbered
> 23.5→23.3, 23.6→23.4, 23.7→23.5, 23.8→23.6 so the feed keys are contiguous. The fold notes above
> and the epic's *Order* line keep their pre-rekey numbers as historical prose; every `Deps:` field
> and in-story pointer below was repointed to the live numbers on 2026-09-18 (the stale `S-23.5`
> self-dependency on 23.5 and the phantom `S-23.7` on 23.6 had made both stories permanently
> not-ready to `marshal factory drain`'s dependency graph).

### Story 23.3: The `.potx` path — template-filled PowerPoints, and every derived file stamped
**Type:** feature • **Effort:** M • **Deps:** S-21.5 • **FR/AD:** `spec-design-sync-loop` CAP-5 • binds `spec-deck-family-lockstep` CAP-3 (the Marp path)
**Surface:** each deck README's registry section (a declared `.potx`, the chosen path), the derive stage calling `pptx-spec`/`pptx-fill` (Story 15.1) for a `.potx` deck and `deck-export` otherwise, derived-file stamps (tree + etag) on every trio/export artifact, tests.
**Given** Story 21.5 regenerates the export set from the refreshed Marp sources for every deck, and the operator ruled PowerPoints come **both ways per deck** — Marp-derived by default, template-filled where a deck declares a `.potx` — while no derived file today records which tree or Design etag it was derived at **When** a registry section may declare a `.potx`, the derive stage routes that deck through `pptx-spec`/`pptx-fill` and every other deck through `deck-export`, and every derived artifact carries a stamp naming the tree and etag it derived at **Then** a `.potx` deck yields a genuinely editable PPTX from its template, a Marp deck yields exactly what 21.5 yields, and the stamps make a stale derived file detectable without opening it
**And** a host without Chrome reports `derive-skipped: no chrome` for the Marp-PPTX step and the run continues

### Story 23.4: PowerPoints push back, and every push proves itself
**Type:** feature • **Effort:** M • **Deps:** S-23.3 • **FR/AD:** `spec-design-sync-loop` CAP-6 • closes Story 5.1's deferred binary-push follow-up
**Surface:** `.../herald/deck_pipeline.py` (`push_exports` gains the PPTX pair once a binary `write_files` shape is proven live; a `--prove` read-back), `.../herald/state.py`, each deck README's ledger section (etag row), tests.
**Given** `herald deck push` already pushes the standalone poster changed-only by content hash and etag-guarded per file, but skips both PPTX because no binary `write_files` wire shape has ever been proven (Story 5.1's recorded deferral), and the read-back proof the 2026-09-14 sweep used is a curl-and-strip recipe an agent runs by hand **When** a binary push is proven live on one PPTX and adopted for the pair, and the push verb reads every pushed file back through the serve URL with the harness stripped **Then** read-back is byte-identical for 100% of pushed files, the etag is recorded in the README ledger and bridge state, and a second push pushes nothing
**And** a read-back mismatch is a refusal that names the file, never a warning

### Story 23.5: The family is browsable and downloadable on Pages
**Type:** feature • **Effort:** M • **Deps:** S-23.3 • **FR/AD:** `spec-design-sync-loop` CAP-7 • `spec-pyforge-pages` CAP-1/CAP-2 (bound, not re-minted)
**Surface:** `docsite/build.py`, `docsite/templates/**` (family page + index), `docsite/content/**` (deck family config), `docs/dashboard/**` (render), tests / `site-check`.
**Given** `docsite/build.py` publishes the standalone infographics into a gallery and nothing else — no PPTX, Marp, executive summary or per-deck page is published or downloadable **When** the site gains one family page per registered deck and an index **Then** each family page shows the poster, the Infographic Deck and the Executive Summary in view, offers the PPTX(s) and Marp sources as downloads, stamps each with its etag and tree, and `site-check` passes
**And** `dashboard.yml` is still the only `deploy-pages` caller and Kedro-Viz is still at `/kedro-viz/`

### Story 23.6: One command, idempotent, reported
**Type:** feature • **Effort:** M • **Deps:** S-21.3, S-21.5, S-23.1, S-23.2, S-23.3, S-23.4, S-23.5 • **FR/AD:** `spec-design-sync-loop` CAP-8, CAP-3 (the sweep half)
**Surface:** `.../herald/cli.py` (`deck sync-all`, `--slug`, `--dry-run`), `pixi.toml` (a `deck-sync-all` task), the run report, `docs/how-to/presentation-deck.md` § *The MCP bridge* (the loop replaces the runbook), tests.
**Given** every stage exists as its own verb — `status` (23.1), the adopt path (23.2), `pull`/`watch` (kernel), `deck-facts --refresh` over every surface (21.3), `deck-trio` (21.1/21.2), `deck-export`/`pptx-fill` (21.5/23.3), `push` with proof (23.4), the family page (23.5) — and an agent runs them from memory **When** `herald deck sync-all` runs them in that order for every registered deck (or one `--slug`): enumerate → pull every twin whose etag moved → refresh → derive → push → prove → publish, and prints a per-deck report — pulled / **overwrote-local** (a repo-side edit Design had not seen, named) / overrode / derived / pushed / published / unchanged **Then** two consecutive runs leave the second reporting every deck `unchanged` with zero writes to git or Design
**And** `--dry-run` prints the same report without writing, and the README/spec runbook points at the command rather than the steps

## Epic 24: What Epic 23's four landings deferred (spec-pyforge-herald CAP-48..50)

Minted 2026-09-18 from the station Dream's same-day Realization-log entry (Dream-append-first). Epic 23
drained to zero today — 23.1 (#1459), 23.2 (#1461), 23.5 (#1463), 23.6 (#1465), all landed by
`marshal factory dispatch` on the Claude harness — and each dispatched session deferred exactly one thing
it could not settle from inside its worktree, twinned as DW-FU-23-2 / DW-FU-23-5 / DW-FU-23-6 in
`deferred-work-ledger.md`. One story per deferral; each closes its DW row with named evidence. **HARD
boundaries:** binds-never-re-mints (24.1 guards a verb that exists, 24.2 gates a build that exists, 24.3
proves a command that exists); one Pages deployment; a live proof is opt-in and operator-run, never a
default gate and never a second PR gate.

### Story 24.1: The windowed Design read never loops on a stalled window
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** `spec-pyforge-herald` CAP-48 • closes DW-FU-23-2
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py` (`_windowed_read`), a typed error in the pipeline's error module, `tests/unit/test_deck_pipeline.py`, `planning-artifacts/deferred-work-ledger.md` (DW-FU-23-2 → done with the test as evidence).
**Given** `_windowed_read` breaks only when `window.last_line >= window.total_lines` and never checks that `last_line` advanced between calls, so a server that repeatedly returns the same window loops forever (Story 23.2's Edge Case Hunter finding; every live call paged forward, so reachability is unproven) **When** a window whose `last_line` did not advance past the previous window's raises a typed pagination error naming the file and the stalled line **Then** a fake transport returning the same `(last_line, total_lines)` pair twice raises that error on the second window, and every existing live-shaped fixture (the 3377-line and 136,293-byte pulls) still pages to completion byte-exact
**And** the error is a refusal that names the file, never a warning or a silent truncation

### Story 24.2: The docsite has a PR gate
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** `spec-pyforge-herald` CAP-49 • closes DW-FU-23-5 • `spec-pyforge-pages` CAP-1 (bound, not re-minted)
**Surface:** `.github/workflows/` (one new `pull_request` lane, path-filtered to `docsite/**`, `docs/dashboard/**` render inputs and the workflow itself, running `docsite/build.py --check` and `site-check`), `pixi.toml` (`pr-preflight` gains the same leg; `site-check` task reused, not re-minted), `docs/how-to/presentation-deck.md` § verify checklist (names the lane), `planning-artifacts/deferred-work-ledger.md` (DW-FU-23-5 → done citing the lane's first green run).
**Given** no `pull_request`-triggered workflow and no `pr-preflight` leg references `docsite` or `site-check` (verified 2026-09-18: `dashboard.yml` runs the build on `push: branches: [main]` only, and `pyforge-herald-test` has zero coverage of `docsite/`), so 23.5's 296-line family-page change merged with every gate green **When** a PR that touches the docsite runs `build.py --check` + `site-check` before merge, locally and in CI **Then** a fixture regression (a family-page template with an unrendered Jinja tag) reds the lane and `main` is green, `pr-preflight` predicts the lane, and `dashboard.yml` is still the only `deploy-pages` caller
**And** the lane is path-filtered so a `recipes/`-only or station-only PR never runs it, and Kedro-Viz stays at `/kedro-viz/`

### Story 24.3: The second `sync-all` run is proven unchanged on a real deck
**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** `spec-pyforge-herald` CAP-50 • closes DW-FU-23-6 • listed in `spec-pyforge-doctor:CAP-77`'s `live-proof-surfaces.md` (bound, not re-minted)
**Surface:** `pixi.toml` (an opt-in `deck-sync-proof` task gated on `HERALD_LIVE_SYNC_PROOF=1`), `src/shared/packages/pyforge-herald/src/pyforge/herald/sync_all.py` (a `--proof-dir` that writes both reports and the etag/tree stamps; no new stage), `.herald/sync-proof/<slug>/` (gitignored runtime output; the operator commits the two reports as the story's evidence under `planning-artifacts/specs/spec-pyforge-herald/sync-proof-2026-09-1x.md`), `_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/live-proof-surfaces.md` (one new row: herald `sync-all` idempotency), `planning-artifacts/deferred-work-ledger.md` (DW-FU-23-6 → done citing the run).
**Given** 23.6's idempotency AC is proven over hand-written fakes and one live smoke that exercised only the skipped path, because no dispatch environment has live Claude Design credentials — the proof needs a person **When** one opt-in command runs `sync-all --slug <seeded deck>` twice against live Design and writes both per-deck reports plus the stamps to a proof dir **Then** the second report is all-`unchanged` with zero git writes and zero Design writes, the artifacts are recorded, and the surface is catalogued as live-proof-only so a static pass never claims it
**And** the task is never in the default gate or any CI lane, and the operator-run half is stated as such in the story's completion note — this story is `done` when the recorded run exists, not when the task does

## Epic 25: Herald runs from the Guild env (spec-pyforge-herald CAP-51)

Minted 2026-09-20 from the station Dream's entry of the same date (operator ruling: only `pyforge-guild` exists at runtime). A new epic because Epic 24 is `done`. One story; the env side is steward 63.6.

### Story 25.1: The deck pipeline runs from the Guild env

As a fleet operator running herald where only `pyforge-guild` exists,
I want `deck_pipeline.py` and `sync_all.py` to shell `deck-export`, `deck-facts` and `deck-trio` through `-e pyforge-guild`,
So that a deck sync never depends on the recipe factory's environment.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-51 • cross-project gate: the three tasks must be in `guild-tasks` first (steward 63.6) — a ledger `blocked`/`backlog` flip the operator makes, per AGENTS.md
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py:497-527` (`DeckExporter` argv), `sync_all.py:348-401` (`FactsRefresher`, the trio step), `tests/unit/test_deck_pipeline.py:2465` and the sync-all tests (argv assertions).
**Given** three shell-outs name `-e local-recipes` for tasks that are herald's own
**When** they name `-e pyforge-guild` and the tasks live in `guild-tasks`
**Then** the argv assertions read the Guild env; `deck-sync-proof`'s opt-in live run still passes; steward 63.6's guard lists no herald offender
**And** `pyforge-herald-test` green
**Outcome (2026-09-20):** done, hand-driven in PR #1551 with steward 63.6 (the gate resolved in one landing) — see the tracked spec's Auto Run Result.

## Epic 26: The dossier states the cutover's control plane (spec-python-foundry-cutover fnd:CAP-14)

Minted 2026-09-25 from steward's `docs/dreams/pyforge-unifying-strategy.md` § *Consolidation —
2026-09-25* (Input 2, folded from PR #1576). A new epic because Epic 22 is `done`. The capability
is steward's (`spec-python-foundry-cutover` fnd:CAP-14); the surface is herald's `docsite/`, so the
story lives here and steward carries index row 67.6. One story; PR #1576's `dossier.yml` diff is
reference only, never merged.

### Story 26.1: The dossier reads the A→B cutover as control-plane fact

As an operator or Smith running the strangler,
I want the dossier's Estate, Foundation, Synthesis and Verified sections to state where the cutover stands, each claim tied to evidence,
So that I read the cutover's state in one place instead of reconstructing it from ledgers, PIN files and chat.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** fnd:CAP-14 • cross-station: steward index 67.6 flips `done` when this closes; reference payload PR #1576 (branch `docs/pyforge-estate-whitepaper`, 118 insertions in `dossier.yml`)
**Surface:** `docsite/content/dossier.yml` (Estate, Foundation, Synthesis and Verified sections), `docsite/` templates only if a new section needs one, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` (new — the structural oracle: every item under the Verified section carries a non-empty `source` naming a `docs/foundry/capability-ledger.yaml` id, a `case-list.md` case id or a CI run URL; no Estate text calls `local-recipes` archived or read-only).
**Given** the dossier (re-verified 2026-09-13) is a forensic inventory of A's stations, and the cutover's state — A/B roles, modes, `pyforge.cutover_root`, the four campaign verbs — lives in the Spec, the capability ledger and B's `PIN.md`
**When** this story lands
**Then** the Estate section states A (`local-recipes`: control plane, oracle, root of record until the flip, never archived) and B (`python-foundry`: lasting root, engines rebuilt from Frame + Spec), the modes with "never `move`", and the four campaign verbs each with a done / not-done line; SBOM claims are labelled A-side; the Verified section cites, per claim, `docs/foundry/capability-ledger.yaml`, B's `case-list.md`, or a named CI run
**And** `pixi run -e site site-check` is green; `test_dossier_structure.py` passes in `pyforge-herald-test` and reds on a planted Verified item without a `source`; no claim reads the cutover as flipped or B as a mirror of A; co-governor reconcile: a memlog entry on every Spec `spec-surface-check` names, then a scoped stamp per Spec, never a bare `--write-baseline`
**Status:** done
**Outcome (2026-09-26):** landed as `df7a651aa9` (Merge pyforge-herald/26-1 into main); tracked spec `specs/spec-26-1-the-dossier-reads-the-a-b-cutover-as-control-plane-fact.md` carries the review triage. (Inline status corrected 2026-09-27; it had read `backlog` since the mint.)

## Epic 27: The docs site matches BMAD-METHOD's pattern (spec-pyforge-herald CAP-52)

Minted 2026-09-27 from the station Dream's 2026-09-20 entry. The operator's ask (09:55Z) was to *"design our docs and docs deployment to GitHub Pages to match what BMAD-METHOD itself does, so that we can reuse their patterns, skills and workflows"*. The research is `research/docs-site-bmad-method-pattern-2026-09-20.md`, and its six decisions are D1–D6 on the Spec memlog; the operator's 2026-09-27 rulings on Pages URLs and `pr-preflight` cost are D7 and D8. A new epic, because Epic 26 is `done`. Epic 22 (CAP-43..47, `done`) made the dossier the Pages root. This epic puts the docs shelf at the root and moves docsite's whole output under `/herald/`, with a redirect page at each HTML path it served at the root before (`/` excepted), which supersedes CAP-44's root and path clauses. **Cross-station gate:** Story 27.5 is minted `blocked` until steward Story 71.2 (`spec-pyforge-steward:CAP-159`, "run the lanes CI would run, read from the workflow files") has landed; the operator flips it. It is a ledger gate because marshal's `Deps:` parser is station-local. **HARD boundaries:** no page under `docs/` moves or is renamed. A vendored upstream file is byte-identical to the recorded `bmad-code-org/BMAD-METHOD` commit or it is not vendored (re-vendor, never fork). `dashboard.yml` stays the only `actions/deploy-pages` caller and keeps its path, because steward's `tests/meta/test_invariants.py` and `src/platform/tests/test_console_parity_homes.py` read it. Nothing under `src/shared/packages/pyforge-doctor/` or another station's tree is edited: `docs/map.yaml` is doctor's registry, read and never written. A `pixi.toml` change is a hand edit, then `pixi lock` and the `environment.yaml` regeneration in the same PR, because the pre-shell hook refuses a live `pixi add`. Every PR carries the `maintenance` label.

### Story 27.1: The docs shelf builds as a Starlight site in place

As an operator who wants to read the docs shelf outside the repo,
I want `docs/` to build as a BMAD-METHOD-shaped Astro + Starlight site without moving or editing a page,
So that upstream's docs tooling applies here and the shelf is readable somewhere other than the repo.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.1; D3, D4, D6); AD-21, AD-4
**Surface:** `docs-site/` (new, vendored from `bmad-code-org/BMAD-METHOD` `docs-site/` at one recorded commit, MIT): `package.json` and `package-lock.json` (upstream's `astro` / `@astrojs/starlight` ranges; the scripts for content this repo does not have are dropped), `.nvmrc`, `astro.config.mjs` (`site`/`base` from `SITE_URL`, unset meaning `/`; no locales; one sidebar group per quadrant, autogenerated until 27.3), `src/content.config.ts` (local: the collection is `docs/{tutorials,how-to,reference,explanation}/**` plus `index.md` and `404.md`; the title comes from frontmatter, else from the page's first `# ` heading, and that heading is not rendered twice; `<quadrant>/README.md` routes to the quadrant index), `src/content/docs` (a symlink to `../../../docs`), `scripts/validate-doc-links.js`, `scripts/validate-sidebar-order.js` and `scripts/fix-doc-links.js` (byte-identical to upstream), and `README.md` (the upstream SHA, the sha256 of each vendored file, the MIT notice, and what is local). Also `docs/index.md` (new landing page: what the shelf is, the four quadrants, links to `/herald/` (the dossier, infographics and deck families) and `/dashboard/kedro-viz/`) and `docs/404.md` (new). In `pixi.toml`, `[feature.site.dependencies]` gains `nodejs` at `[feature.python]`'s pin (`>=24.19.0,<27.0,!=25.*`), plus the tasks `docs-site-install` (`npm ci`, `cwd = "docs-site"`) and `docs-site-build` (the Astro build to `docs-site/build/site/`, depending on `docs-site-install`). Then `pixi.lock` (`pixi lock` after the hand edit), `environment.yaml` (regenerated, expected byte-identical), `.gitignore` (`docs-site/node_modules/`, `docs-site/build/`, `docs-site/.astro/`), and `src/shared/packages/pyforge-herald/tests/meta/test_docs_site.py` (new; a structural oracle that needs no Node: the symlink target, the pin equal to `[feature.python]`'s, both tasks with their `cwd`, the `.nvmrc` major inside the pin, `docs/index.md` and `docs/404.md` present, each vendored file's sha256 equal to the value `docs-site/README.md` records, the three ignores).
**Given** `docs/` holds the Diátaxis shelf — 60 `docs/map.yaml` pages, none with a `title:` key, each opening with a `# ` heading, quadrant indexes named `README.md` — and nothing publishes it
**When** `pixi run -e site docs-site-build` runs on a clean checkout
**Then** it exits 0 and `docs-site/build/site/` holds `index.html`, `404.html`, and one page per `docs/map.yaml` entry, each titled from its heading with that heading rendered once; the quadrant indexes are served at `/tutorials/`, `/how-to/`, `/reference/` and `/explanation/`; no page from `docs/{dreams,specs,governance,intake,foundry,dashboard}/` is built
**And** `git diff --stat origin/main -- docs/` lists only `docs/index.md` and `docs/404.md` as added; `pixi project export conda-environment -e build` leaves `environment.yaml` byte-identical; `test_docs_site.py` passes in `pyforge-herald-test`
**Status:** done

### Story 27.2: One Pages artifact carries the docs site, the dossier and the dashboard

As an operator publishing the estate's pages,
I want one Pages artifact with the Starlight site at the root, docsite's whole output under `/herald/` with every old root URL redirected there, and the dashboard tree under `/dashboard/`, deployed by the one workflow that already deploys Pages,
So that the docs, the dossier and Kedro-Viz share one site, no existing public URL silently changes meaning, and no second `deploy-pages` caller races the first.

**Type:** feature • **Effort:** M • **Deps:** S-27.1 • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.2; D2, D7, D8); AD-21; supersedes CAP-44's root and path clauses, keeps CAP-44/CAP-49's single-deployment rule
**Surface:** `docsite/tools/assemble_pages.py` (new; a pure `assemble(...)` and a `--check` mode). It mounts docsite's whole output under `docs-site/build/site/herald/` (`docsite/build.py --out … --check`) and copies the tracked `docs/dashboard/` tree, minus its `README.md`, under `docs-site/build/site/dashboard/`. It then writes one redirect page for every HTML file docsite wrote, except the root `index.html`, at that file's old root path (for example `dossier/index.html` → `herald/dossier/`, `decks/<slug>/infographic-deck.html` → `herald/decks/<slug>/infographic-deck.html`). The set is derived from the `herald/` tree, never a hand-kept list — 44 pages on 2026-09-27, out of 45 HTML files. Each target is relative, so it works under any Pages `base`. It refuses, with exit 1 and the path named, when a mount point or a redirect path already exists in Starlight's output. The root `index.html` is the single named exception: Starlight's landing (`docs/index.md`, Story 27.1) owns `/` and links to `/herald/`. Non-HTML files (`assets/site.css`, `.nojekyll`, and the 69 deck downloads under `decks/<slug>/downloads/`) cannot carry an HTML redirect on static Pages. They move to `herald/` with no redirect, so their old paths return 404 rather than serve different content. `--check` asserts `index.html`, `404.html`, `herald/index.html`, `herald/dossier/index.html`, `dashboard/kedro-viz/index.html`, the `kedro-viz/` redirect, and one redirect page per HTML file under `herald/` except its root index, each resolving to its target. It also asserts that every relative `href`/`src` in the `herald/` tree resolves inside the artifact. In `pixi.toml`, `[feature.site.tasks]` gains `pages-build` (`docs-site-build`, then the herald and dashboard mounts and the redirects) and `pages-check` (the assembler's `--check`, depending on `pages-build`). `pr-preflight` is not changed: its `{ task = "site-check", environment = "site" }` leg stays exactly as today, and Story 27.5 owns the `pr-preflight` lane. Also: `docs-site/astro.config.mjs` (`redirects`: `/kedro-viz/` → `/dashboard/kedro-viz/`); `docsite/content/site.yml` (the Kedro-Viz neighbour `href` becomes `../dashboard/kedro-viz/`, `rel`-prefixed so it resolves at every depth under `/herald/`, and its comment is updated); `docsite/README.md` and `docs/dashboard/README.md` (the new mount points and the redirects). `.github/workflows/dashboard.yml` is reshaped into upstream `docs.yaml`'s two jobs with its path kept: a build job (checkout; setup-pixi `environments: site`, one `pixi-version:` pin, registry site `dashboard.yml setup-pixi`; `configure-pages`, whose `base_url` feeds `SITE_URL`; `pixi run --frozen -e site pages-check`; the advisory `site-verify` step, kept `continue-on-error`; `upload-pages-artifact` of `docs-site/build/site`) and a deploy job (`needs: build`, `environment: github-pages`, `deploy-pages`). Its triggers, permissions and `concurrency: pages` stay as they are, and its header keeps the race note. `.github/workflows/docsite-check.yml` replaces its pip-installed `build.py --check` leg with `pixi run --frozen -e site pages-check`, so the PR lane predicts the reshaped deploy. Its `pull_request` and `push` path filters gain `docs/**` and `docs-site/**`, because the lane now builds `docs/`; this moved here from 27.4 (D8), and Story 27.5's selection keys on these paths. `.gitignore` drops the `docs/dashboard/{index.html,.nojekyll,assets/,dossier/,infographics/,decks/,artifact/}` block once nothing writes there. `src/shared/packages/pyforge-herald/tests/meta/test_pages_artifact.py` is new: `dashboard.yml` is the only file under `.github/workflows/` that uses `actions/deploy-pages`; it uploads `docs-site/build/site`; its concurrency group is `pages`; it triggers on `push: main` and `workflow_dispatch`; `docsite-check.yml` runs `pages-check` and carries both new path filters; `pr-preflight`'s `site-check` leg is unchanged. Unit tests over a temp tree cover the happy path, a redirect written per HTML page, a refused collision (a mount or a redirect path already present in Starlight's output), the root exception, and a missing mount.
**Given** the Pages root is the dossier landing page that `dashboard.yml` builds into `docs/dashboard/` (CAP-44), serving `/`, `/dossier/`, `/infographics/…`, `/decks/…` and `/artifact/dossier.html`, with Kedro-Viz at `/kedro-viz/`, and Story 27.1's site builds to `docs-site/build/site/`
**When** `pixi run -e site pages-build` and then `pixi run -e site pages-check` run
**Then** both exit 0, and the artifact holds `index.html` (Starlight), `herald/index.html`, `herald/dossier/index.html`, `dashboard/kedro-viz/index.html`, a `kedro-viz/` page that redirects to `/dashboard/kedro-viz/`, and a redirect page at each former root HTML path (`dossier/index.html` → `/herald/dossier/`, and so on for the infographics, deck family pages and `artifact/dossier.html`) except `/`. A planted collision (a Starlight page at a redirect path or a mount point) or a removed mount makes `pages-check` exit 1 and name the path
**And** `dashboard.yml` is the only workflow using `actions/deploy-pages` and it uploads `docs-site/build/site`; `pr-preflight`'s `site-check` leg is unchanged; steward's `tests/meta/test_invariants.py` and `src/platform/tests/test_console_parity_homes.py` pass unedited; `pixi run -e pyforge-guild pixi-version-check` is green; `test_pages_artifact.py` passes in `pyforge-herald-test`
**Status:** done

### Story 27.3: The sidebar is generated from docs/map.yaml order

As a docs author,
I want the site's sidebar to follow `docs/map.yaml`'s page order, generated at build time,
So that the shelf keeps one registry, doctor's map, and reordering a page takes one edit there.

**Type:** feature • **Effort:** S • **Deps:** S-27.1 • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.3; D1); AD-21 • Kinship: doctor 30.2 owns `docs/map.yaml` and its schema; this story only reads it
**Surface:** `docs-site/scripts/sidebar_from_map.py` (new, local). It reads `docs/map.yaml` and writes `docs-site/src/sidebar.generated.json`: one group per quadrant in the order the quadrants first appear in `map.yaml`, each item a page slug in `map.yaml` order, and a quadrant's `README.md` as its group index. Its `--check` mode exits 1, naming the page, when a `map.yaml` path has no file, when a quadrant page is missing from `map.yaml`, or when a page is listed twice. Also: `docs-site/astro.config.mjs` (the sidebar is read from the generated JSON; the per-quadrant autogenerate from 27.1 is removed); `pixi.toml` (a `docs-site-sidebar` task in `[feature.site.tasks]`, which `docs-site-build` depends on); `.gitignore` (`docs-site/src/sidebar.generated.json`, generated and never tracked); and `src/shared/packages/pyforge-herald/tests/unit/test_docs_site_sidebar.py` (new; it imports the generator by path and checks that order is preserved, that swapping two fixture entries swaps the output, that a missing page, an unmapped page or a duplicate exits 1, and that the live `docs/map.yaml` generates with no finding).
**Given** 27.1's sidebar is autogenerated per quadrant (alphabetical), while `docs/map.yaml` is the shelf's registry with an explicit page order
**When** `pixi run -e site docs-site-build` runs (it regenerates the sidebar first)
**Then** the built sidebar lists every `map.yaml` page exactly once, grouped by quadrant, in `map.yaml` order; swapping two entries in `map.yaml` alone swaps them in the built sidebar; no page under `docs/` gains a `sidebar:` key
**And** `docs-currency-check` and `docs-map-hygiene-check` report no new finding; `test_docs_site_sidebar.py` passes in `pyforge-herald-test`
**Status:** done

### Story 27.4: The docs validators gate every PR

As a reviewer,
I want upstream's link and sidebar validators to run on every PR that touches the docs, and locally in `pr-preflight`,
So that a dead link or a broken sidebar order cannot merge while every gate is green.

**Type:** feature • **Effort:** M • **Deps:** S-27.2, S-27.3 • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.4; D5, D6); AD-21
**Surface:** In `pixi.toml`, `[feature.site.tasks]` gains `docs-site-validate-links` (`node docs-site/scripts/validate-doc-links.js`), `docs-site-validate-sidebar` (`node docs-site/scripts/validate-sidebar-order.js`, then `python docs-site/scripts/sidebar_from_map.py --check`) and `docs-site-validate` (both); `pr-preflight` gains `{ task = "docs-site-validate", environment = "site" }`, with its description saying why. In `.github/workflows/docsite-check.yml`, a step runs `pixi run --frozen -e site docs-site-validate`; the `docs/**` and `docs-site/**` path filters are already there from 27.2 (D8). `pr-preflight`'s `docs-site-validate` leg needs only node (no npm install, no build), so it runs unconditionally until steward Story 71.2 selects it by `docsite-check.yml`'s paths, like every other lane. The 16 link findings the vendored `validate-doc-links.js` reported on 2026-09-27 are fixed in their pages, never by editing the validator: `docs/dreams/README.md` (`../../AGENTS.md`, `../specs/`), `docs/dreams/archive/pyforge-unifying-strategy-2026-08-23-topology.md` (`marshal-token-economy.md`), `docs/how-to/antigravity-developer-startup.md` (a `file:///` path), `docs/how-to/disaster-recovery.md` (`restore.md`), `docs/how-to/feedstock-platform-expansion.md` (two `.claude/skills/…` links), `docs/how-to/ocp-cluster-bringup.md` (`../../../ingest/…`), `docs/how-to/restore-operations.md` (`DR.md` twice), `docs/reference/README.md` (three directory links), `docs/reference/conda-forge-packaging-inventory-operations_replay.md` (`scripts/` and `conf/` links) and `docs/tutorials/getting-started.md` (`../how-to/`). A dead link is repaired or removed, a directory link points at its index page, and a repo file outside `docs/` is linked by its `https://github.com/rxm7706/local-recipes/blob/main/<path>` URL. `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_validators.py` is new: the three tasks are registered; `docsite-check.yml` carries the step; `pr-preflight` carries the leg; the vendored validators' sha256 still equals what `docs-site/README.md` records.
**Given** the vendored `validate-doc-links.js` exits 1 over `docs/` (268 files scanned, 16 findings in 10 files, measured 2026-09-27) and no lane runs it
**When** the findings are fixed in their pages and the validators are wired as pixi tasks, a `docsite-check.yml` step and a `pr-preflight` leg
**Then** `pixi run -e site docs-site-validate` exits 0 on the story's tree; a planted dead link in any quadrant page makes it exit 1 and name the page; two pages with the same `sidebar.order` in one directory make `docs-site-validate-sidebar` exit 1
**And** `docsite-check.yml` runs the validators on a PR that touches `docs/**`; `pr-preflight` carries the leg; the vendored validators are byte-identical to the recorded upstream commit; `test_docs_site_validators.py` passes in `pyforge-herald-test`; the fixed pages keep `docs-currency-check` and `docs-map-hygiene-check` free of new findings
**Status:** done

### Story 27.5: pr-preflight runs the Pages build check only when docsite-check.yml's paths change

As a contributor pushing a branch,
I want `pr-preflight` to run the Pages build check (`pages-check`: `npm ci`, the Astro build, the dossier mount) only when my diff touches the paths that trigger `docsite-check.yml` in CI,
So that a change far from the docs does not pay for a site build, and the local run still predicts the CI lane that would run.

**Type:** feature • **Effort:** S • **Deps:** S-27.2 • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.5; D8); AD-21 • cross-project gate: steward Story 71.2 (`spec-pyforge-steward:CAP-159`) must have landed first — the ledger key is minted `blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local)
**Surface:** `pixi.toml`, and only `pr-preflight`'s lane list: its `{ task = "site-check", environment = "site" }` leg is replaced by `{ task = "pages-check", environment = "site" }`, with its description saying why. It is a replacement, not an addition, because `pages-check` depends on `pages-build`, which already runs `docsite/build.py --check` (the whole of `site-check`). Keeping both would build the dossier twice per preflight. `site-check` stays a pixi task for the local docsite loop (`docsite/README.md`). The lane is selected by steward Story 71.2's workflow-derived filter, which reads `docsite-check.yml`'s own `paths` (set by 27.2) through the lane-to-workflow binding 71.2 defines. No second, hand-kept path list is written anywhere. `src/shared/packages/pyforge-herald/tests/meta/test_preflight_pages_lane.py` is new. It checks that `pr-preflight` carries `pages-check` in `site` and no `site-check` leg, that the lane is bound to `docsite-check.yml` the way 71.2 reads it, and, against `docsite-check.yml`'s `paths` under GitHub's glob semantics, that a diff touching only `src/shared/packages/pyforge-marshal/` matches no path while one touching `docs/how-to/x.md` matches.
**Given** steward Story 71.2 has landed (pr-preflight selects each lane by its CI workflow's `paths`), and Story 27.2 made `docsite-check.yml` run `pages-check` on `docs/**`, `docs-site/**`, `docsite/**`, `docs/dashboard/**`, `presentations/**`, `pixi.toml` and the workflow itself
**When** `pr-preflight` selects its lanes for a fixture diff
**Then** a diff touching only `src/shared/packages/pyforge-marshal/` leaves `pages-check` unselected, and a diff touching `docs/how-to/x.md` selects it, as shown by 71.2's own selection report
**And** `test_preflight_pages_lane.py` passes in `pyforge-herald-test`; `pr-preflight` never runs `site-check` and `pages-check` together
**Status:** done

### Story 27.6: The docs site builds from a clean checkout

As an operator who builds the docs site from a fresh clone or in CI,
I want every file the Starlight config loads to be tracked, the URL helper vendored byte-identical from upstream, and a test that fails when a docs-site import resolves to a file git does not track,
So that `docs-site-build` works on any checkout and Stories 27.2–27.4 build on a site that exists.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-52 (FR-8.1; D6); AD-21 rule 5 (re-vendor, never fork) and rule 4 (built outputs stay ignored); Story 27.1 shipped the site • repairs the divergence the PRD's and spine's § Currency reconciliation — 2026-10-07 recorded and did not repair • Dream 2026-10-08 (docs-site helper)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `docs-site/src/lib/site-url.mjs` (new and tracked: upstream `bmad-code-org/BMAD-METHOD` `docs-site/src/lib/site-url.mjs` at the recorded commit `561eeedf386bc7cb164c577c423dc4484056a759`, git blob `7bc47ba8b85f88ae009d6b322c730440c745a9da`, 1032 bytes, sha256 `734c233ba2d1e601771caf05b55a99d3db35576fe0305e8e341e5e18daeb3520`, byte-identical); `docs-site/README.md` (the helper joins the vendored sha256 table and leaves "Local-only files"); `.gitignore` (one negation, `!docs-site/src/lib/`, in the Story 27.1 docs-site block; the general `lib/` rule at `:40` stays); `src/shared/packages/pyforge-herald/tests/meta/test_docs_site_imports_tracked.py` (new); `.github/workflows/pyforge-station-tests.yml` (herald's job also runs on `docs-site/**`: both `paths:` lists and herald's `job_paths`, as Story 28.1 did for `presentations/**`)
**Spec:** `planning-artifacts/specs/spec-27-6-the-docs-site-builds-from-a-clean-checkout.md`
**Given** `docs-site/astro.config.mjs:4` importing `./src/lib/site-url.mjs`, a file the root `.gitignore` rule `lib/` (`:40`) ignores and git has never tracked, so a fresh clone's `pixi run -e site docs-site-build` exits 1 at "Unable to load your Astro config" (measured on `054bb4e795`), while `tests/meta/test_docs_site.py` never resolves the config's imports
**When** the upstream helper is vendored and tracked behind a narrow `.gitignore` exception, and a meta test resolves every relative import in the tracked docs-site sources against `git ls-files`
**Then** in a fresh `git clone` of the story's branch, with `SITE_URL` and `GITHUB_REPOSITORY` unset, `pixi run -e site docs-site-build` exits 0 and writes `docs-site/build/site/index.html` and `404.html` (64 HTML pages on 2026-10-08); `git check-ignore -q docs-site/src/lib/site-url.mjs` exits 1, and `git check-ignore --no-index -q` still exits 0 for `lib/probe.py` and `docs-site/lib/probe.mjs`
**And** the meta test passes on the fixed tree, fails naming the path when the helper is untracked (`git rm --cached`, the mutation), and fails on a synthetic tree whose config imports an untracked or a missing file; `test_vendored_files_match_readme_sha256` checks the helper's sha256; `pixi run --frozen -e pyforge-herald pyforge-herald-test` green
**Status:** done

## Epic 28: Each deck keeps one current version of each export (spec-pyforge-herald CAP-53)

Minted 2026-09-28 from the station Dream's entry of the same date. It takes up the steward Dream's
2026-09-25 repo-size seed (`docs/dreams/pyforge-unifying-strategy.md`), which found `presentations/`
at 47% of the tracked tree and parked a "latest deck per topic" working set in the cutover's Story
44.5. The operator ruled on 2026-09-28 to spec it now, independent of the cutover: *keep the latest
deck per topic in `presentations/`; older dated versions are pruned or moved, and git history keeps
them.* Decisions D1–D5 are on the Spec memlog. Epic 28 is new, because Epic 27 belongs to CAP-52.

**Measured 2026-09-28** (`c660efec81`):
- `presentations/` holds 944 tracked files and 134.69 MB.
- 118 dated export kinds; 62 carry more than one date.
- 74 superseded files (26 `.pptx`, 36 `.md`, 12 `.html`), 54.14 MB, across 11 topics.
- After the prune: 870 files and 80.55 MB, with the tracked tree at about 232 MB.

**The rule (D2):** a kind is one directory, the filename stem before `-YYYY-MM-DD`, and the
extension. The newest date is the current version, and a `.stamp.json` sidecar goes with its
file. This is the rule `docsite/build.py` `_listed_files`, `deck_pipeline._newest_dated_match`,
`deck_export.find_source` and `deck_facts._marp_source` already apply, so the prune changes no
published or pushed byte.

**HARD boundaries:**
- Superseded exports are deleted with `git rm`, never moved to an archive folder (D1).
- The rule has no exceptions (D4).
- No undated file under `presentations/` is touched: `project/*.dc.html`, the standalone posters,
  `facts.yaml`, `README.md`. The one exception is Story 28.1's correction of
  `pyforge-unifying-strategy/README.md`'s artifact tree (D5).
- No steward-owned text is edited: the Charter, steward's deferred-work ledger, and
  `.steward/deck-integrity-baseline.json`. That baseline is gitignored and exists on neither
  checkout. Steward Story 59.4's `deck-drift` fingerprints the one pulled Design artifact given as
  `--path`, so far only ever a `project/*.dc.html`, so there is nothing to re-stamp.
- Story 44.5's estate-move filter is not touched.
- The spec-surface reconcile is a memlog entry naming every removed path, followed by one scoped
  stamp per Spec the detector names, never a bare `--write-baseline`.
- Every PR carries the `maintenance` label.

### Story 28.1: Each deck keeps one current version of each export

As a maintainer who clones, copies or ships `local-recipes`,
I want `presentations/` to carry only the current version of each dated deck export, and a check that reds a superseded one,
So that 54 MB of superseded exports stop riding in every working tree and copy while git history keeps them, and they cannot quietly regrow.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-53 (FR-9.1; D1–D5); AD-4 (amended 2026-09-28) • co-governing Specs: `spec-pyforge-core` (`spec-pyforge-core:CAP-8`'s station-tests lane; every station's `src/`), `spec-pyforge-doctor` (governs `docs/how-to/presentation-deck.md`)
**Surface:**
- `presentations/<topic>/src/{pptx,marp}/`: `git rm` every superseded dated export, the 74 files
  measured on 2026-09-28, re-derived at landing by the new module's own report, with any
  `.stamp.json` sidecar of a removed file.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_versions.py` (new, stdlib-only).
  - The D2 rule: `superseded(root)` returns each superseded export with its current version.
  - `python -m pyforge.herald.deck_versions [--root presentations]` prints one line per superseded
    file and exits 1 if there is any, 0 otherwise.
- `src/shared/packages/pyforge-herald/tests/meta/test_deck_working_set.py` (new). The live
  `presentations/` tree has zero superseded exports. Over fixture trees:
  - a kind with two dates reports the older one and names the newer
  - `<slug>-infographic` and `<slug>-infographic-deck-narration` stay separate kinds
  - a sidecar follows its file
  - undated files and single-date kinds are never reported
  - the CLI exits 0 or 1 to match
- `src/shared/packages/pyforge-herald/tests/unit/test_story_19_4_warden_deck.py`. Its three
  real-tree tests stop opening `pyforge-warden-deck-2026-09-10.pptx` and `-2026-07-15.pptx` by
  path, because both are superseded (D4). They read a deck regenerated from the tracked
  `presentations/pyforge-warden/src/content_plan.json` with `pptx_pipeline.run_fill` into
  `tmp_path` (a module-scoped fixture), and compare provenance against the one current
  `pyforge-warden-deck-*.pptx`, resolved by the module, never a pinned date.
- `.github/workflows/pyforge-station-tests.yml`: `presentations/**` joins both `on.paths` lists,
  and the herald leg of the `changes` job diffs `presentations` as well as its package. The `core`
  output is unchanged, so a `presentations/**`-only diff runs `herald-test` and not `core-test`.
- `docsite/build.py`: the `_listed_files` docstring only. The behaviour is unchanged; the
  docstring stops saying superseded exports stay on disk.
- `presentations/pyforge-unifying-strategy/README.md:29-35`: the artifact tree names the
  2026-09-15 files.
- `docs/how-to/presentation-deck.md`:
  - § Standard export set gains the one-version rule.
  - The pptx-fill exemplar line (`:536`) points at the regeneration command instead of the 09-10
    file.
  - The `.pptx` gotcha (`:659-660`) says a new dated export replaces its predecessor.
  - The worked examples keep their filenames as history (D5).
- `_bmad-output/projects/*/planning-artifacts/specs/spec-*/.memlog.md` for the reconcile entries,
  and `scripts/.spec-surface-baseline.json` for the scoped stamps.

**Given** `presentations/` carries 74 superseded dated exports (54.14 MB) beside their current versions, no check notices, and a deck-only PR runs no herald test
**When** the superseded exports are pruned and the rule, its meta test and the CI trigger land
**Then** `python -m pyforge.herald.deck_versions` exits 0 on the story's tree and exits 1 naming each planted superseded file and its current version; `git ls-files presentations | wc -l` and the tree's bytes drop by the pruned count and size, both recorded before and after in the story's Verification notes (944 → 870 and 134.69 → 80.55 MB on the 2026-09-28 tree); `pixi run -e site site-check` exits 0 and publishes the same 69 family downloads; the Story 19.4 tests pass against the regenerated deck
**And** `pyforge-station-tests.yml` selects `herald-test` for a `presentations/**`-only diff and steward's `test_workflow_path_filters_match.py` stays green; `spec-surface-check` is green after the memlog reconcile and one scoped stamp per Spec it names; `pyforge-herald-test` is green
**Status:** done

### Story 28.2: A new export replaces the version it supersedes

As a maintainer running `herald deck sync-all` or `deck-export`,
I want each writer of a dated export to retire the older versions of the kind it just wrote,
So that the one-version rule Story 28.1 checks holds after every sync, without a hand prune.

**Type:** feature • **Effort:** S • **Deps:** S-28.1 • **FR/AD:** spec-pyforge-herald CAP-53 (FR-9.2; D3); AD-4 (amended 2026-09-28) • co-governing Spec: `spec-pyforge-core` (every station's `src/`)
**Surface:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_versions.py` gains
  `retire_superseded(written)`. It deletes the strictly older dated versions of the written file's
  kind, and their `.stamp.json` sidecars, and returns what it removed.
  - It never deletes the written file, a newer version, another kind or an undated file.
  - When a newer version already exists, it removes nothing and reports the written file as
    superseded.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py`: `pull_marp_source`
  (`:808-842`), `pull_standalone_bundle` (`:908-937`) and `PptxTemplateExporter.export`
  (`:583-600`) call it after a successful write only.
- `scripts/deck_export.py`: `stamp_marp_kinds` (`:199-205`) and the three dated outputs (`:283-309`: the standalone,
  the infographic PPTX and the deck PPTX) call it after each successful write. It already imports `pyforge.herald.stamps`.
- `src/shared/packages/pyforge-herald/tests/unit/test_deck_versions.py` (new) and the writer tests
  in `tests/unit/test_deck_pipeline.py`, `tests/unit/test_sync_all.py` and
  `tests/scripts/test_deck_export.py`.

**Given** every dated writer adds a new file and none removes the one it supersedes, so a `sync-all` after Story 28.1's prune would regrow the tree
**When** a writer writes `<stem>-<newer date>.<ext>` beside `<stem>-<older date>.<ext>`
**Then** only the newer file of that kind remains, its sidecar with it; a failed write retires nothing; a backdated write (`DECK_EXPORT_DATE` older than the current file) removes nothing and is reported; other kinds and undated files are untouched; `python -m pyforge.herald.deck_versions` exits 0 after a fixture `sync-all`
**And** a second `sync-all` run still reports every deck `unchanged` with zero writes (CAP-36/CAP-50); `test_deck_versions.py` and the writer tests pass in `pyforge-herald-test`
**Status:** done

## Epic 29: Each current export is also kept in object storage (spec-pyforge-herald CAP-54)

Minted 2026-09-28 (night) from the station Dream's entry of the same night, which triaged the
airgapped-decks intake (`archive/docs/intake/airgapped_pptx_architecture_specification.md`). The
operator ruled that decks stay tracked and that each current export is *also* published to the
object store with a metadata row; bytes in PostgreSQL were rejected. Decisions D1–D4 are on the
Spec memlog, and AD-22 is new on the spine.

**Cross-station gate:** both stories are minted `blocked` until steward Story 74.1 has landed.
74.1 is the object-storage seam's first-consumer contract: the configuration names, the bucket and
prefix, and the Helm values. The operator flips the two keys. It is a ledger gate because
marshal's `Deps:` parser is station-local.

**HARD boundaries:**
- Decks stay tracked. AD-4 and CAP-53's one-version rule do not change, and CAP-35's downloads
  still build from tracked files.
- No bytes in PostgreSQL: no `BinaryField` and no `BYTEA`.
- `src/platform/` never imports `pyforge.*`, and the base herald package imports neither `django`
  nor the host's `config` modules.
- No `django-cors-headers`, and no route sends `Access-Control-Allow-Origin`.
- No new package path: the new modules live in `pyforge-herald` and `django-herald`.
- No steward-owned file is edited. The chart's bucket and prefix values and the seam contract are
  Story 74.1's.
- PostgreSQL stays at 17 (fnd:CAP-12).
- Every story spec carries the `pyforge.herald.deck_publish` flag block, and every PR carries the
  `maintenance` label.

### Story 29.1: herald deck publish puts each current export in the object store

As an operator inside the enterprise network,
I want `herald deck publish <slug>` to put each current export of a deck in the object store, with its metadata,
So that git stops being the only place the exports live, and the portal has something to serve.

**Type:** feature • **Effort:** M • **Deps:** S-28.1 • **FR/AD:** spec-pyforge-herald CAP-54 (FR-10.1; D1, D2); AD-22 • cross-project gate: steward Story 74.1 must have landed first — the ledger key is minted `blocked` and the operator flips it, per AGENTS.md (marshal's `Deps:` parser is station-local) • flag: `pyforge.herald.deck_publish`
**Surface:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_store.py` (new): the store port
  (`put_if_absent`, `head`, `open_stream`), its S3 adapter configured from the environment under
  Story 74.1's contract, and an in-memory fake for the suite.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_publish.py` (new). It resolves each
  current export through `pyforge.herald.deck_versions` (Story 28.1), hashes it with sha256,
  streams it to `<prefix>/sha256/<hex>` when that key is absent, and writes the deck's manifest,
  `<prefix>/manifests/<slug>.json`.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`: `herald deck publish <slug>
  [--dry-run]` and `herald deck exports <slug> --json`. With the flag OFF, both stay listed as
  disabled and exit 2.
- `src/platform/config/flags.json`: the key `pyforge.herald.deck_publish`, `defaultVariant` off.
- The flag is read through `pyforge.core.flags.read_boolean`, steward Story 75.1's contract. If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- If the adapter's S3 client library is not already in the `pyforge-herald` and `pyforge-guild`
  environments: `pixi.toml` (a hand edit, then `pixi lock`), `pixi.lock`, and `environment.yaml`
  regenerated in the same PR, with `pyforge-station-tests` run before the push.
- Tests in the herald package: `tests/unit/test_deck_store.py`, `tests/unit/test_deck_publish.py`,
  `tests/meta/test_deck_store_import_boundary.py`, and an ON/OFF flag test.
**Given** each current export lives only in git, and the platform's object-storage seam has no consumer
**When** `herald deck publish <slug>` runs with the flag ON against a local store (the `platform-object-storage` silo server)
**Then** it exits 0; each current export sits at `<prefix>/sha256/<hex>` and reads back byte-identical; the manifest carries topic, kind, date, size, content type, sha256 and source commit for each; a second run uploads nothing; `herald deck exports <slug> --json` prints the records
**And** with the flag OFF both verbs are listed as disabled and exit 2 with a "flag off" message; the boundary test finds no `django` or `config` import in the base package; `pyforge-herald-test` is green
**Status:** done

### Story 29.2: The published exports are listed and streamed behind the herald role

As a reader inside the enterprise network,
I want the platform to know which exports are published and to stream one to me only when I hold the herald role,
So that a deck can be downloaded from the platform with no CORS hole and no bytes in the database.

**Type:** feature • **Effort:** M • **Deps:** S-29.1 • **FR/AD:** spec-pyforge-herald CAP-54 (FR-10.2; D3, D4); AD-22 • cross-project gate: steward Story 74.1 must have landed first — the ledger key is minted `blocked` and the operator flips it • flag: `pyforge.herald.deck_publish`
**Surface:**
- `src/shared/packages/django-herald/src/django_herald_portal/models.py` (new): `DeckExport`, a
  projection with no binary field; `migrations/0001_initial.py`; a `refresh_deck_exports`
  management command that upserts from `herald deck exports --json` through the portal's
  `PortalClient`.
- `src/platform/db/changelog/changes/` and `db.changelog-master.yaml`: one namespaced changeset for
  that migration, at the id the sqlmigrate extraction map assigns
  (`src/platform/tests/policy/test_sqlmigrate_extraction.py`).
- `src/shared/packages/pyforge-herald/src/pyforge/herald/station_api.py`:
  `GET /stations/herald/api/v1/deck-exports` and `GET /stations/herald/api/v1/deck-exports/{sha256}`,
  registered through the entry point the host already loads by name
  (`src/platform/config/station_api.py:122`). The read gate accepts a portal browser session that
  carries the herald role, and the story records how.
- The route handlers read the flag through `pyforge.core.flags.read_boolean`, steward Story 75.1's
  contract; `refresh_deck_exports` reads it through `django_pyforge.flags`. If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- Tests: `src/platform/tests/test_herald_deck_exports.py` (the list, a chunked stream, 401, 403,
  404, no CORS header, flag OFF 404, the projection and its refresh command) and herald-package
  unit tests for the handlers over the store fake.
**Given** Story 29.1 publishes exports and their manifest to the store, and nothing in the platform can list or serve them
**When** the projection, its changeset and the two routes land
**Then** `refresh_deck_exports` fills `DeckExport` from the manifest and the model has no binary field; the list route returns the records; the stream route streams the bytes in bounded chunks with the record's content type; an anonymous call gets 401, a caller without the herald role 403, and an unknown sha256 404; no response carries `Access-Control-Allow-Origin`
**And** `test_sqlmigrate_extraction.py` and `test_liquibase_ddl_governance.py` stay green; no `pyforge.*` import appears under `src/platform/`; with the flag OFF both routes answer 404; `platform-ci-local -- --test` and `pyforge-herald-test` are green
**Status:** done

## Epic 30: A deck is readable in the browser from its HTML twin (spec-pyforge-herald CAP-55)

Minted 2026-09-28 (night) from the same Dream entry. The operator ruled that the viewer shows
Herald's own decks through their HTML twins, the Marp HTML and the React bundle, and that no
`.pptx` parser runs in the browser (PPTXjs was rejected). Decision D5 is on the Spec memlog; the
twins are served under AD-22, and AD-12's Pitch tab is amended. Both stories follow Epic 29
through station-local `Deps:`, so they also wait on steward Story 74.1.

**Measured 2026-09-28** (`cfae04e14b`):
- 15 current standalone twins (`src/marp/<slug>-infographic-standalone-<date>.html`). 2 of them
  load from another origin: agentic-sdlc's (fonts.googleapis.com) and pyforge-warden's (twemoji
  SVGs from cdn.jsdelivr.net).
- 14 React/JSX decks. Every `index.html` loads Google Fonts from fonts.googleapis.com and
  fonts.gstatic.com, and their `dist/` bundles are gitignored.

**HARD boundaries:**
- No browser-side `.pptx` parser, and no PPTXjs, jQuery or JSZip anywhere.
- No twin is published or served while it references another origin.
- A twin is served under the portal's own origin, with no CORS header.
- `dist/` stays gitignored (AD-4). A bundle lives in the store, never in git.
- Vendored fonts come from npm font packages resolved at build time; no font binary is tracked.
- Warden scans the vendored JavaScript like any other dependency; this epic adds no second verdict.
- Every story spec carries the `pyforge.herald.deck_viewer` flag block, and every PR carries the
  `maintenance` label.

### Story 30.1: A deck's HTML twins are self-contained and published

As an operator publishing decks for readers inside the airgap,
I want every deck's HTML twin to load nothing from another origin, and `herald deck publish` to put the twins in the store,
So that the portal can show a deck where fonts.googleapis.com and jsDelivr are unreachable.

**Type:** feature • **Effort:** M • **Deps:** S-28.2, S-29.1 • **FR/AD:** spec-pyforge-herald CAP-55 (FR-10.3; D5); AD-22 • flag: `pyforge.herald.deck_viewer`
**Surface:**
- `presentations/<slug>/index.html`, `package.json` and `vite.config.js` for the 14 React decks:
  fonts come from npm font packages (for example `@fontsource/*`) instead of Google Fonts, and
  `base: './'` lets a bundle resolve under any prefix.
- The two standalone twins that load from another origin are re-exported through
  `deck-export <slug> html` with the reference vendored: agentic-sdlc's Google Fonts import, and
  pyforge-warden's twemoji images (inlined, or Marp's emoji image conversion turned off).
  `scripts/deck_export.py` gains that option if it needs one. Story 28.2's writer retires each
  predecessor.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/twins.py` (new): the zero-origin scan
  (`src`, `href`, `url()`, `@import`), the React build (`npm ci`, then `vite build` in the deck
  folder), and the bundle manifest.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_publish.py`: with the flag ON,
  publish also puts the twins in the store (a standalone as one object; a bundle as one object per
  file plus a path-to-key manifest), and refuses a twin that fails the scan, naming the file and
  the origin.
- `src/platform/config/flags.json`: `pyforge.herald.deck_viewer`, `defaultVariant` off.
- The flag is read through `pyforge.core.flags.read_boolean`, steward Story 75.1's contract. If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- Tests: `tests/meta/test_twins_zero_origin.py` (the live tree's 15 current standalones and 14 deck
  `index.html` files), `tests/unit/test_twins.py`, the publish cases, and an ON/OFF flag test.
**Given** 2 of 15 current standalone twins and all 14 React decks load from another origin, and no bundle is ever built for a reader
**When** the fonts and images are vendored and the twin publisher lands
**Then** the zero-origin scan passes on every current standalone, every deck's source `index.html` and a built bundle; publish refuses a planted twin that names another origin, naming the file and the origin, and exits non-zero
**And** with the flag ON, `herald deck publish <slug>` puts the twins in the store and records them in the manifest; with it OFF, publish behaves exactly as Story 29.1 left it; `pyforge-herald-test` is green
**Status:** done

### Story 30.2: The herald portal shows a deck in the browser from its HTML twin

As a reader inside the enterprise network without PowerPoint,
I want to open a deck from the herald portal and read it in my browser,
So that I can see the current deck without a download or a desktop application.

**Type:** feature • **Effort:** M • **Deps:** S-29.2, S-30.1 • **FR/AD:** spec-pyforge-herald CAP-55 (FR-10.4; D5); AD-22, AD-12 (amended 2026-09-28 (night)) • flag: `pyforge.herald.deck_viewer`
**Surface:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/station_api.py`:
  `GET /stations/herald/api/v1/deck-twins/{slug}/{path}` resolves a path through the current
  twin's bundle manifest (or the standalone) and streams it from the store. It uses Story 29.2's
  herald-role read gate, and its responses carry a Content-Security-Policy that names no origin
  other than `'self'`.
- `src/shared/packages/django-herald/src/django_herald_portal/views.py`, `urls.py` and
  `templates/herald_portal/`: `decks/` lists the decks from `DeckExport`, and `decks/<slug>/view/`
  frames the twin route in a sandboxed iframe and offers the `.pptx` as a download. Both views use
  `require_station_role("herald")`. `home.html`'s Pitch tab links to the list.
- The twin route reads the flag through `pyforge.core.flags.read_boolean`, steward Story 75.1's
  contract; the django-herald views read it through `django_pyforge.flags`. If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- Tests: `src/platform/tests/test_herald_portal_deck_viewer.py` (the list, the viewer, 403 without
  the role, the CSP header, flag OFF 404), and a Playwright check that opens one standalone and one
  bundle and records zero requests to any other origin.
**Given** Epic 29 serves published exports and Story 30.1 publishes self-contained twins, but the portal shows only one deck's status
**When** the deck list, the twin route and the viewer land
**Then** `/stations/herald/decks/` lists every published deck, and `/stations/herald/decks/<slug>/view/` renders its twin with every asset request answered by the portal's own origin, which the Playwright run proves by recording zero requests to another origin; a `.pptx` is offered only as a download
**And** an anonymous call is refused and a caller without the herald role gets 403; with the flag OFF the list and viewer answer 404 and the home page is unchanged; `platform-ci-local -- --test` and `pyforge-herald-test` are green
**Status:** done

### Story 30.3: Every React deck's fonts resolve from npm and its lock installs

As an operator publishing decks for readers inside the airgap,
I want every React deck to install from its lock and build from the registry alone, with Archivo Expanded served from a package npm publishes,
So that `herald deck pull` can prove a deck again and a bundle carries every face it names.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-55 (FR-10.3; Story 30.1, `697c985d25`); AD-22; AD-4 (`dist/`, `node_modules/` and every font binary stay untracked) • Dream 2026-10-14 (archivo-expanded)
**Flag:** none (a fix, spec-feature-flag-governance Q1; Story 30.1 vendored the deck sources' fonts outside `pyforge.herald.deck_viewer`, which gates only twin publishing)
**Surface:** `presentations/<deck>/package.json`, `package-lock.json`, `src/main.jsx` and `src/index.css` for the 13 Archivo decks (deckcraft, presenton-pixi-image, pyforge-atlas, pyforge-doctor, pyforge-genesis, pyforge-herald, pyforge-marshal, pyforge-mason, pyforge-scribe, pyforge-steward, pyforge-warden, unity-data-stack, wasm-analytics-stack) and `presentations/agentic-sdlc/package-lock.json`; `src/shared/packages/pyforge-herald/tests/meta/test_deck_lockfiles_current.py` (new); `docs/how-to/presentation-deck.md` and `.claude/skills/pyforge-herald/active/SKILL.md` only where either names the phantom package (neither does at `846d8383f5`); the memlogs of every Spec `spec-surface-check` names, and `scripts/.spec-surface-baseline.json`.
**Spec:** `planning-artifacts/specs/spec-30-3-every-react-deck-s-fonts-resolve-from-npm-and-its-lock-installs.md`
**Given** `846d8383f5`. Thirteen decks declare `@fontsource/archivo-expanded`, which the registry does not hold (`npm view` and `npm install` answer E404), and none of the 14 `package-lock.json` files carries a `@fontsource` entry, so `npm ci` exits 1 in every deck (E404 in the 13, EUSAGE out-of-sync in agentic-sdlc) and a build in a `node_modules` that predates Story 30.1 fails with `Rollup failed to resolve import "@fontsource/archivo/400.css"`; `NpmLocalProver` cannot pass and no deck records a bridge etag
**When** each Archivo deck depends on `@fontsource-variable/archivo` in place of the phantom package, drops the three `archivo-expanded` imports, declares `'Archivo Expanded'` once in `src/index.css` as the variable face at `font-stretch: 125%` (the declaration `docsite/assets/fonts/fonts.css` carries), and every lock is regenerated from the registry with no local shim
**Then** `npm ci --no-audit --no-fund` and `npm run build` exit 0 in all 14 decks; a built bundle carries `archivo-latin-wdth-normal-*.woff2` and a `@font-face` for `Archivo Expanded` with `font-stretch:125%`, and `pyforge.herald.twins.scan_tree` finds no other origin in it; no `package.json` line other than the one dependency moves, and no deck's content, weights or `index.html` change
**And** `tests/meta/test_deck_lockfiles_current.py` reads every `presentations/*/package.json` against its lock offline: a declared dependency with no `node_modules/<name>` lock entry, or a lock root that disagrees with the manifest, fails that deck's case (14/14 fail on `846d8383f5`'s locks and pass after); `pyforge-herald-test` is green, every Spec `spec-surface-check` names is reconciled and stamped scoped, and `dist/`, `node_modules/` and every font binary stay untracked
**Status:** done

## Epic 31: The docs site deploys to a second host from the same artifact (spec-pyforge-herald CAP-56)

Minted 2026-09-28 (night) from the same Dream entry. The operator rejected a second Pages artifact.
The need is a second host, an internal GitHub Enterprise Pages site, for the one artifact AD-21
defines. Decision D6 is on the Spec memlog, and AD-21 is amended to "one artifact, N hosts". Both
stories follow Story 27.2, which assembles the artifact (station-local `Deps:`).

**HARD boundaries:**
- One artifact and one deploy caller per repository: `dashboard.yml` stays the only
  `actions/deploy-pages` caller, and no second workflow, assembler or artifact definition appears.
- Nothing in the artifact calls another origin at runtime: no fetch, XHR, script, stylesheet,
  font or image from another origin. No page calls the platform, and no host gets a CORS rule.
- The public site's URLs do not change.
- A vendored upstream file stays byte-identical to its recorded commit (AD-21 rule 5).
- `docs/map.yaml` is doctor's registry. Story 31.2 adds one row for its page and reconciles it on
  `spec-pyforge-doctor`.
- No `pixi.toml` change is expected; if one is needed, `environment.yaml` regenerates in the same
  PR.
- Story 31.1 carries the `pyforge.herald.pages_second_host` flag block, Story 31.2 is
  `flag-exempt: docs-only`, and every PR carries the `maintenance` label.

### Story 31.1: The Pages artifact builds for the host that deploys it

As a maintainer who deploys the docs site to GitHub Enterprise Pages inside the enterprise,
I want the one Pages build to take the site URL and base path of the host that runs it,
So that the same artifact works on github.io and on the enterprise host, with nothing calling across origins.

**Type:** feature • **Effort:** S • **Deps:** S-27.2 • **FR/AD:** spec-pyforge-herald CAP-56 (FR-10.5; D6); AD-21 (amended 2026-09-28 (night): one artifact, N hosts) • flag: `pyforge.herald.pages_second_host`
**Surface:**
- The assembler and `pages-build` that Story 27.2 adds under `docs-site/`: take a site URL and a
  base path as inputs, feed them to Astro's `site` and `base` and to docsite's `/herald/` mount,
  and default to today's public values.
- `.github/workflows/dashboard.yml`: pass `actions/configure-pages`' `base_url` and `base_path`
  outputs to the build when the flag is ON.
- `pages-check`: exit 1 when a script, stylesheet, font, image, `fetch(` or XHR in the artifact
  names another origin, or when an internal link is absolute to a host other than the configured
  one. Plain navigation links pass.
- `src/platform/config/flags.json`: `pyforge.herald.pages_second_host`, `defaultVariant` off, and no
  second flag file.
- The build step that chooses the host inputs reads the flag through
  `pyforge.core.flags.read_boolean`, steward Story 75.1's contract, in an env that carries
  `pyforge-core` (the `site` env gains no pyforge dependency). If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- Tests: `src/shared/packages/pyforge-herald/tests/meta/test_pages_second_host.py` (both inputs,
  the flag-OFF fallback, each planted cross-origin kind) and the `pages-check` fixtures.
**Given** Story 27.2's artifact is built for the public github.io root only
**When** the build takes the host's site URL and base path
**Then** `pixi run -e site pages-build` with a fixture enterprise URL and base path produces an artifact whose internal links and assets resolve under that base, and with the public values produces today's artifact; with the flag OFF the host inputs are ignored and the public build results
**And** `pages-check` exits 0 on both builds and exits 1 on each planted cross-origin kind and on an absolute link to the other host; exactly one workflow uses `actions/deploy-pages`; `pyforge-herald-test` is green
**Status:** done

### Story 31.2: How to deploy the docs site to GitHub Enterprise Pages

As an operator of the enterprise GitHub,
I want a how-to that takes the repository's Pages site from mirror to a working internal URL,
So that the enterprise deploy is repeatable and does not live in one person's head.

**Type:** docs • **Effort:** S • **Deps:** S-31.1 • **FR/AD:** spec-pyforge-herald CAP-56 (FR-10.5; D6); AD-21 • flag-exempt: docs-only
**Surface:**
- `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md` (new). It covers keeping the
  enterprise copy of the repository in step with `main`; enabling Pages with GitHub Actions as its
  source; a runner that reaches the internal conda mirror (linking
  `docs/how-to/air-gapped-mirror-setup.md` rather than restating it); turning
  `pyforge.herald.pages_second_host` on; and checking the deployed site with `pages-check` and a
  browser that has no route to the internet.
- `docs/map.yaml`: one row for the page (owner herald, kind authored), reconciled on
  `spec-pyforge-doctor`; `docs/MAP.md` re-rendered with `docs-map-render`.
- `docs/how-to/README.md`: one link line.
**Given** Story 31.1 makes the build take the deploying host's URL, and no written procedure exists for the enterprise side
**When** the how-to lands
**Then** it names each enterprise-side step with its command or setting, links the air-gapped mirror how-to instead of restating it, and ends with the check that the deployed site makes no request to another origin
**And** `docs-map-hygiene-check` and `docs-currency-check` exit 0, and `pyforge-herald-test` is green
**Status:** done

### Story 31.3: The public Pages build loads no third-party resource from herald's own pages

As a reader of the docs site on the public host or inside the enterprise,
I want herald's pages to load their fonts from the site itself, with no stylesheet, preconnect or font from another origin,
So that the artifact meets AD-21's no-cross-origin rule on every host, and Story 31.1's check starts from a clean `/herald/` tree.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-56 (FR-10.5; D6); AD-21 (amended 2026-09-28 (night): no runtime cross-origin call); CAP-52 (Story 27.2 mounted `/herald/`) • repairs what Story 31.1's cross-origin check found on the real artifact • Dream 2026-10-08 (Pages fonts) • operator decision 2026-10-08: lands before Story 31.1
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `docsite/templates/shell_page.html.j2` and `docsite/templates/shell_artifact.html.j2` (the two preconnects and the Google Fonts stylesheet go); `docsite/assets/fonts/` (new: the vendored woff2 faces for Big Shoulders Display, IBM Plex Sans, IBM Plex Mono, Archivo and Archivo Expanded, their OFL-1.1 licences, one `@font-face` stylesheet); `docsite/build.py` (copies the faces; `publish_infographic` and `publish_family_views` replace each published copy's Google Fonts links and preconnects with a relative link to the vendored stylesheet; `check()` gains an external-origin problem and an unresolved-face problem); `docsite/README.md` (the vendored-fonts table: source, licence, sha256; the "published unmodified" lines name the rewrite); `src/shared/packages/pyforge-herald/tests/meta/test_docsite_zero_origin.py` (new); `src/shared/packages/pyforge-herald/tests/unit/test_docsite_build.py` (the two new problems). Not touched: `presentations/**` (the Design twins), `docs/dashboard/**` (Kedro-Viz, exempted by 31.1), `docsite/tools/**` and `dashboard.yml` (31.1's surface)
**Spec:** `planning-artifacts/specs/spec-31-3-the-public-pages-build-loads-no-third-party-resource-from-herald-s-own-pages.md`
**Given** 135 third-party references in all 45 herald pages, one stylesheet from `fonts.googleapis.com` and two preconnects (`fonts.googleapis.com`, `fonts.gstatic.com`) per page. Story 31.1's `pages-check` finds them on the real artifact, and `pyforge.herald.twins.scan_tree` finds them in a `docsite/build.py` build of `8a2da2c010`. They are emitted by `shell_page.html.j2:13-15` and `shell_artifact.html.j2:6-8` (Big Shoulders Display, IBM Plex) and by the 30 Design-twin copies `build.py` publishes (Archivo, Archivo Expanded)
**When** the faces are vendored under `docsite/assets/fonts/` and every herald page points at them, and `build.py --check` fails a page that names another origin
**Then** the scan over a fresh build returns 0 findings; no herald page carries a stylesheet, preconnect or font load from any third-party origin; `git grep -E 'fonts\.(googleapis|gstatic)\.com' -- docsite/` prints nothing; and, with Story 31.1's check, `pages-check` reports 0 findings under `herald/`
**And** every `@font-face` `url()` resolves inside the output or is a `data:` URI; every vendored file's sha256 matches its README row; `build.py --check` exits 1 on a planted stylesheet, preconnect, `@import` or `url()`; no file under `presentations/` changes; `pyforge-herald-test` and `site-check` are green
**Status:** done

## Epic 32: A deck exports as a native, editable .pptx through pptxgenjs-plus (spec-pyforge-herald CAP-57)

Minted 2026-09-28 (night) from the same Dream entry. The operator ruled that `pptxgenjs-plus`
becomes an *additional* export kind, native and editable, beside `marp --pptx` and the python-pptx
fill, and that neither of those retires. Decision D7 is on the Spec memlog, and AD-3 is amended.
Mason's `pptxgenjs-plus-jsx` recipe (mason Story 21.5) is a kinship, not a dependency: it matters
only for JSX-authored decks.

**HARD boundaries:**
- `marp --pptx` and the python-pptx fill do not change, and their outputs stay byte-identical.
- The new output is its own kind, `src/pptx/<slug>-deck-native-<date>.pptx`, and never supersedes
  the Marp export.
- It runs from the Guild env, never `-e local-recipes`.
- The `pixi.toml` change is a hand edit followed by `pixi lock`, because the pre-shell hook refuses
  a live `pixi add`. `environment.yaml` is regenerated in the same PR, and `pyforge-station-tests`
  runs before the push (AGENTS.md checklist item 7).
- No mason file changes.
- The story spec carries the `pyforge.herald.deck_export_native` flag block, and the PR carries
  the `maintenance` label.

### Story 32.1: A deck exports as a native, editable pptx through pptxgenjs-plus

As a presenter who needs to edit a deck in PowerPoint,
I want `herald deck pptx-native <slug>` to write a native `.pptx` whose slides are real text, tables and notes,
So that I can change a deck without rebuilding it from images, and without Chrome.

**Type:** feature • **Effort:** M • **Deps:** S-28.2 • **FR/AD:** spec-pyforge-herald CAP-57 (FR-10.6; D7); AD-3 (amended 2026-09-28 (night)) • flag: `pyforge.herald.deck_export_native`
**Surface:**
- `src/shared/packages/pyforge-herald/src/pyforge/herald/exporters.py`: `PptxgenjsExportPlugin`
  (format id `pptxgenjs`) on `DECK_EXPORT_HOOK_SPEC`, beside the three default plugins.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/pptx_native.py` (new): the slide model
  from the deck's current Marp source (per slide: title, bullets, tables, speaker notes), written
  as JSON; the Node call; and `retire_superseded` after a successful write (Story 28.2).
- `src/shared/packages/pyforge-herald/src/pyforge/herald/node/pptx_native.mjs` (new, package
  data): reads the JSON and writes the `.pptx` with `pptxgenjs-plus`, resolved through
  `NODE_PATH=$CONDA_PREFIX/lib/node_modules`.
- `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`: `herald deck pptx-native <slug>`.
  With the flag OFF it stays listed as disabled and exits 2.
- `pixi.toml`: `pptxgenjs-plus = ">=4.2.1"` in `[feature.pyforge-guild.dependencies]`, and in
  `[feature.pyforge-herald.dependencies]` with `nodejs` at the `python` feature's spec, so
  `pyforge-herald-test` runs the Node driver; then `pixi.lock`, and `environment.yaml`
  regenerated.
- `src/platform/config/flags.json`: `pyforge.herald.deck_export_native`, `defaultVariant` off.
- The flag is read through `pyforge.core.flags.read_boolean`, steward Story 75.1's contract. If
  75.1 has not landed, the story adds `read_boolean` to `pyforge.core` in exactly 75.1's shape
  (`src/shared/packages/pyforge-core/src/pyforge/core/flags.py` and its test), never a station-local reader.
- Tests: `tests/unit/test_pptx_native.py` (the slide model), `tests/integration/test_pptx_native_render.py`
  (a fixture deck rendered and read back with python-pptx), and an ON/OFF flag test.
**Given** every standard `.pptx` comes from `marp --pptx` as image slides that need Chrome, and `pptxgenjs-plus` sits only in the `local-recipes` env
**When** the plugin, the Node driver, the verb and the environment change land
**Then** `pixi run -e pyforge-guild herald deck pptx-native <slug>` exits 0 on a fixture deck and writes `<slug>-deck-native-<date>.pptx`; python-pptx reads it back with one slide per Marp slide, titles and bullet text as text frames, tables as table graphic frames, speaker notes in each notes slide, and no picture shape standing in for a slide; a second run on a later date leaves one version of the kind; the Marp and pptx-fill exports are byte-unchanged
**And** with the flag OFF the verb is listed as disabled and exits 2 with a "flag off" message; `environment.yaml` is regenerated in the same PR; `pyforge-station-tests` and `pyforge-herald-test` are green
**Status:** done

### Story 32.2: The native pptx export carries every speaker note and every text block

As a presenter who edits a deck in PowerPoint,
I want every speaker note, multi-line ones included, and every paragraph, list, heading, table and code block on a slide to reach the native `.pptx`,
So that the editable export is the whole deck, not its bullets.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-57 (FR-10.6; D7); AD-3 (amended 2026-09-28 (night), corrected 2026-10-08); Story 32.1 shipped the export • repairs the FR-10.6 divergence the PRD's § Currency reconciliation — 2026-10-08 recorded and did not repair • Dream 2026-10-08 (native pptx notes)
**Flag:** none (a fix, spec-feature-flag-governance Q1; the verb stays behind `pyforge.herald.deck_export_native`)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/pptx_native.py` (notes from any comment that is not a Marp directive, single- or multi-line; an ordered list of body blocks after the title); `src/shared/packages/pyforge-herald/src/pyforge/herald/node/pptx_native.mjs` (draws each block as native text, in order); `tests/unit/test_pptx_native.py`, `tests/integration/test_pptx_native_render.py`, `tests/meta/test_pptx_native_live_decks.py` (new: the measure over the current Marp decks). Not touched: `pptx_pipeline.py`, `exporters.py`, `deck_versions.py`, `scripts/deck_export.py`, the flag, `presentations/**`
**Spec:** `planning-artifacts/specs/spec-32-2-the-native-pptx-export-carries-every-speaker-note-and-every-text-block.md`
**Given** `pptx_native.py:101` keeps a note only when one line opens and closes the comment, the body loop (`:121-143`) keeps only the first heading, the last table and `-`/`*` bullets, and the model (`:35-41`) and driver (`pptx_native.mjs:24-57`) have no body text. Measured on `8a2da2c010` with the parser over the 15 current decks (263 slides): all 50 multi-line notes (every `agentic-sdlc` note) are lost, and 410 paragraph lines, 26 numbered-list lines, 109 later headings, 12 fenced blocks and 10 inline-HTML lines are dropped
**When** the parser keeps every non-directive comment as a note and every text block in source order, and the driver draws each one
**Then** a fixture deck rendered and read back with python-pptx carries each slide's full notes (multi-line, several per slide) and every block's text in a text frame or table cell, in order; `<!-- _class: … -->` and `<!-- paginate: false -->` are not notes; no picture shape stands in for text
**And** `tests/meta/test_pptx_native_live_decks.py` finds zero lost notes and zero lost text lines across the current decks; Story 32.1's assertions still hold; the Marp and pptx-fill paths are unchanged; `pyforge-herald-test` is green with the render tests run, not skipped
**Status:** done

### Story 32.3: The native pptx export takes its fonts, colours and spacing from the design tokens

As a presenter whose decks follow the Modernist identity,
I want the native `.pptx` to take every face, size, colour and margin from the Modernist design tokens,
So that it matches the rest of the deck family and a token change reaches it without a code change.

**Type:** fix • **Effort:** M • **Deps:** S-32.2 • **FR/AD:** spec-pyforge-herald CAP-57 (FR-10.6; D7); AD-5 (Modernist design tokens as single authority) and § Invariants by Slice, PPTX Generation ("token-driven"); AD-3 as amended • repairs the PPTX-invariant divergence the spine's § Currency reconciliation — 2026-10-08 recorded and did not repair • Dream 2026-10-08 (native pptx tokens)
**Flag:** none (a fix, spec-feature-flag-governance Q1; the verb stays behind `pyforge.herald.deck_export_native`)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/pptx_native.py` (a stdlib token reader over `presentations/_design-systems/modernist/`: `theme.json`, `styles.css`'s heading weight, `templates/deck/index.html`'s `--type-*`/`--pad-*`/`--baseline`; a `tokens` block in the model JSON; a named error when a token is missing); `src/shared/packages/pyforge-herald/src/pyforge/herald/node/pptx_native.mjs` (every face, size, colour and offset from that block, scaled from the 1920×1080 canvas); `tests/unit/test_pptx_native.py`, `tests/integration/test_pptx_native_render.py` (read-back and a mutated-token render), `tests/meta/test_pptx_native_driver_has_no_literals.py` (new). Read, never written: `presentations/_design-systems/modernist/**`. No `design-tokens.json` is minted: none exists (`git log --all` is empty), and a second copy of the values would be a second authority (AD-5)
**Spec:** `planning-artifacts/specs/spec-32-3-the-native-pptx-export-takes-its-fonts-colours-and-spacing-from-the-design-tokens.md`
**Given** the driver hardcodes `LAYOUT_16x9` (`pptx_native.mjs:22`), every offset, and font sizes of 32, 18 and 14 pt (`:33`, `:40`, `:45`), and sets no face or colour, while the Modernist tokens herald binds every deck to (`transport/base.py:113`) are tracked under `presentations/_design-systems/modernist/`
**When** `pptx_native.py` reads those tokens and the driver takes every visual value from them
**Then** a fixture deck read back with python-pptx shows Archivo (the heading and body families from `theme.json`), sizes of `--type-title`, `--type-body` and `--type-small` scaled to the slide, `palette.text` text on a `palette.bg` background, and a title offset of `--pad-x` scaled; a render with mutated tokens follows the mutation
**And** a missing token file or key stops the export with a named error, exit 1, nothing written and nothing retired; the driver source holds no hex colour, `fontFace` literal or numeric size or offset literal; no file under `presentations/` changes; `pyforge-herald-test` is green
**Status:** done

## Epic 33: The genesis deck counts archived Dreams where they now live (spec-one-chain-per-station CAP-11)

Minted 2026-09-29 from `docs/governance/spec-one-chain-per-station/SPEC.md` CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`): archived Dreams leave `docs/dreams/` for `archive/docs/dreams/`,
and CHAIN-STANDARD §11 requires every reader that lists Dreams to follow them before the first fold PR moves a file.
`scripts/deck_facts.py` is one such reader: for the `pyforge-genesis` deck it counts Dreams by status, and spec-surface
puts it on Herald. Herald mints no CAP and registers no FR for this story: the CAP is the Guild Spec's, enumerated here
and in that Spec's `.memlog.md`, as doctor's relay epics do. **HARD boundaries:** no file moves in this story; the deck's
poster is not edited; `deck-facts --check` stays advisory. Doctor Epic 36 and marshal Epic 75 carry the other readers. The
story is a `chore`.

### Story 33.1: deck-facts counts Dreams under the archive too

As the owner of the genesis deck's fact ledger,
I want the Dream counts to include `archive/docs/dreams/`,
So that moving archived Dreams to one archive home does not make the deck report fewer Dreams.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-11 (CHAIN-STANDARD §11: readers follow the move); `spec-deck-family-currency` CAP-2 (the facts ledger)
**Surface:** `scripts/deck_facts.py` (the `pyforge-genesis` branch counts `archive/docs/dreams/*.md` that carry a frontmatter `status` alongside `docs/dreams/*.md`, and each fact's source names both globs), `tests/scripts/test_deck_facts.py`.
**Given** `dreams_total` and `dreams_<status>` count only `docs/dreams/*.md`
**When** a fixture archived Dream moves to `archive/docs/dreams/`
**Then** `dreams_total` and `dreams_archived` keep their values, and each fact's source names both globs
**And** on today's tree every count derived from `docs/dreams/` is unchanged and the six Dreams already under `archive/docs/dreams/` (`deckcraft`, `design-code-bridge`, `herald-pitch-deck-family-expansion`, `modernist-identity`, `pyforge-genesis`, `video-scripts`) are added to `dreams_total` and `dreams_archived`, counted as archived whatever their frontmatter `status` *(amended 2026-09-30, operator ruling: location is the archive signal, CHAIN-STANDARD §11)*; the test covers a moved Dream and an archive with no status; `pixi run --frozen -e pyforge-herald pyforge-herald-test` is green
**Status:** done

## Epic 34: Herald cites the deck how-to, not the retiring intake stub (spec-one-chain-per-station CAP-11)

Minted 2026-09-29 from `docs/governance/spec-one-chain-per-station/SPEC.md` CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`). `docs/specs/` retires, and its `presentation-deck.md` is a stub
whose body already lives at `docs/how-to/presentation-deck.md`. CHAIN-STANDARD §11 requires every reader to follow before
the PR that moves the stub (doctor Story 37.1). Herald's code, skill, tests and deck READMEs still cite the stub. Herald
mints no CAP and registers no FR for this story: the CAP is the Guild Spec's, enumerated here and in that Spec's
`.memlog.md`, as doctor's relay epics do. **HARD boundaries:**
- No behaviour changes: every edit is a citation in a comment, docstring, help text, skill section, test constant, fixture
  text or README.
- The stub itself does not move in this story.
- No deck poster or export is re-rendered.

Atlas Epic 26, steward Epic 77 and marshal Epic 76 carry the other readers. The story is a `chore`.

### Story 34.1: Herald cites the deck how-to, not the intake stub

As the owner of the deck family,
I want every Herald citation of the deck contract to name `docs/how-to/presentation-deck.md`,
So that retiring `docs/specs/` leaves no Herald file pointing at an archived stub.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** `spec-one-chain-per-station:CAP-11` (CHAIN-STANDARD §11: readers follow the move)
**Surface:**
- Code: `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py` (four citations), and
  `scripts/deck_export.py`, `scripts/deck_facts.py` and `scripts/deck_trio.py` (one each).
- `pixi.toml`: three task descriptions. `docs/how-to/pixi-tasks.md` is regenerated with `scripts/docs_pixi_tasks.py`.
- `.claude/skills/bmad-agent-herald/SKILL.md` (the AD-2 section), with the `DECK_PIPELINE_SPEC` constant in
  `tests/meta/test_slides_generator_routing.py`.
- Test text: the docstring in `tests/meta/test_deck_registry_sections.py`, and the README fixture text in
  `tests/unit/test_deck_pipeline.py`.
- The 15 `presentations/*/README.md` that cite the stub.
**Given** herald's code, skill, tests and deck READMEs cite `docs/how-to/presentation-deck.md`, whose body lives at
`docs/how-to/presentation-deck.md`
**When** each citation names the how-to, keeping its section name
**Then** no herald-owned live file names `docs/how-to/presentation-deck.md`, and every cited section exists in the how-to
(*The MCP bridge*, *Standard export set*, *Artifact dependency tree*, the large-file uploads note)
**And** `environment.yaml` regenerates unchanged; `spec-surface-check` exits 0 after a memlog entry and a scoped stamp for each
Spec it names (`spec-pyforge-herald`, `spec-design-code-bridge`, `spec-modernist-identity`); `pixi run --frozen -e
pyforge-herald pyforge-herald-test` green
**Status:** done

## Epic 35: Phase 4+5 of the deferral burn-down: herald's open medium and low deferrals

Minted 2026-10-03 from the station Dream's Realization log entry of the same date: the operator's Phase 4+5 rulings on the deferral burn-down (open medium and low rows close together through fix stories; then, the same day, exactly one story per station). One `fix` story, no CAP, no flag; it closes 10 open rows: 6 medium, 4 low (the eleven follow-up-review rows left it by operator ruling 2026-10-03 and run as review batches) (measured with a parser over the station's `deferred-work-ledger.md`), each with a `resolution:` and a cited `verified:` line. **HARD boundaries:** no blanket closure (a row closes only by a landed fix or the cited line that already holds it); each fix is pinned by a test that fails without it. The one open high row (DW-21-7-1) is outside Phases 4 and 5.

### Story 35.1: The deck transport, sync-all, deck tooling and docs site close their open deferrals

As the owner of the deck family,
I want herald's open medium and low deferred-work rows fixed where they live,
So that the deferral burn-down closes them with landed fixes and cited evidence, not a blanket close.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** the capabilities that shipped each behaviour (the stories each row names); no new CAP, no flag (`spec-feature-flag-governance` Q1) • **Closes:** DW-21-7-2, DW-FU-23-6-1, DW-FU-21-2, DW-FU-24-2-1, DW-FU-18-1, DW-FU-18-3, DW-FU-15-1-2, DW-FU-21-10, DW-FU-21-3, DW-herald-59-6
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/` (`transport/mcp_transport.py`, `transport/agent_sdk_transport.py`, `deck_pipeline.py`, `sync_all.py`, `pptx_pipeline.py`), the herald tests; `docsite/build.py`; `scripts/deck_trio.py`, `scripts/deck_facts.py`, `tests/scripts/test_deck_trio.py`, `tests/scripts/test_deck_facts.py`; `presentations/**` (the four posters' markup, the presenton README); `scripts/detectors.py` and `tests/scripts/` (a pin test only, if none exists); the herald `deferred-work-ledger.md`
**Given** herald's 10 open medium and low deferred-work rows in scope (measured 2026-10-03 with a parser over the ledger)
**When** each is fixed where its behaviour lives and the three whose fix already landed are re-read and pinned
**Then** `list_files` parses the live server's answer, `deck sync-all` publishes the standalone poster, `deck-trio --deck` derives all ten PyForge posters, `docsite/build.py` has unit tests, and an ambiguous layout name is refused
**And** each row is closed with a `resolution:` naming this story and a `verified:` line citing the `path:line` it fixed; no poster is re-pushed and no visible poster text changes; `pixi run --frozen -e pyforge-herald pyforge-herald-test` green
**Spec:** `planning-artifacts/specs/spec-35-1-the-deck-transport-sync-all-deck-tooling-and-docs-site-close-their-open-deferrals.md`
**Status:** done

### Story 35.2: The docs-site checks and the sync-proof row close on real evidence

As the owner of the deck family,
I want Story 35.1's unfinished items done and its records corrected,
So that every closed row rests on a test that can fail or a proof that exists.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the capabilities that shipped each behaviour (Story 35.1's rows); no new CAP, no flag •
**Surface:** `docsite/build.py` tests (`src/shared/packages/pyforge-herald/tests/unit/test_docsite_build.py`), `scripts/deck_trio.py` and `tests/scripts/test_deck_trio.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/pptx_pipeline.py`, `presentations/presenton-pixi-image/README.md`; the herald `deferred-work-ledger.md` and memlog
**Spec:** `planning-artifacts/specs/spec-35-2-the-docs-site-checks-and-the-sync-proof-row-close-on-real-evidence.md`
**Given** Story 35.1's post-landing review
**When** each docs-site check gets a failing-case test, the act vocabulary and a unique layout name are pinned, and the tautological hash branch goes
**Then** DW-FU-24-2-1 closes on tests that fail without their check, and DW-FU-23-6-1 is reopened until a live proof exists
**And** the README, DW-FU-20-2's record and the herald memlog are corrected and stamped; `pixi run --frozen -e pyforge-herald pyforge-herald-test` green

## Epic 36: The CI live demo retires to the archive once a ship records itself locally

Minted 2026-10-10 from the station Dream's Realization log entry of the same date (live demo archive): the operator's
ruling "Archive after 19.2". One `fix` story, no CAP, no flag. It runs after Story 19.2 lands. Epic 19 closes then, and
its HARD boundary (`herald-live-demo.yml` stays disabled) binds Epic 19's own stories, so the archive opens this epic.
**HARD boundaries:**
- Nothing is deleted: the workflow moves by `git mv` into `archive/.github/workflows/`, byte-identical (CHAIN-STANDARD
  §11).
- No workflow is enabled, rewritten or added, and no GitHub setting changes.
- Herald's webhook, host, caller and scheduler behaviour does not change: inside the package, only docs, docstrings and
  comments move.
- Historical planning files, the Dreams' dated entries and `pixi.toml`'s dated 2026-08-21 `requires-pixi` comment keep
  their mentions.

### Story 36.1: The CI live-demo workflow moves to the archive and its readers follow

As the owner of herald's live backend,
I want the retired CI demo moved to the archive and every live file that names it repointed at the local proof,
So that nothing in the estate presents a disabled, throwaway-store workflow as the way a ship is proven.

**Type:** fix • **Effort:** M • **Deps:** S-19.2 • **FR/AD:** `spec-pyforge-herald` CAP-38 (← `spec-herald-moments-2-4-live-backend` LB-2; Story 13.6 shipped the workflow as its CI-contained demo); doctor:CAP-77's catalog row for herald; CHAIN-STANDARD §11 (one archive home); no new CAP, no flag (`spec-feature-flag-governance` Q1: a fix needs none)
**Surface:**
- The move: `.github/workflows/herald-live-demo.yml` → `archive/.github/workflows/herald-live-demo.yml`.
- `scripts/pixi_version_registry.py` (the site at `:82`), and the `bump-pixi-version` description in `pixi.toml`
  (`:1244`), with `docs/how-to/pixi-tasks.md` regenerated and its `docs/map.yaml` stamp advanced; `environment.yaml`
  regenerated (expected unchanged).
- Doctor's catalog row, `spec-pyforge-doctor/live-proof-surfaces.md:28`, and `_HERALD_NAMED_NON_PACKAGE_PATHS` in
  `src/shared/packages/pyforge-doctor/tests/unit/test_sources_live_proof_surfaces.py:457-460`.
- `docs/reference/github-workflows.md:20`, `docs/how-to/github-actions-recipe-ci.md:31`, and the comment at
  `.github/actions-policy.toml:24`.
- Herald: `docs/operator-guide.md`, `docs/cli-runbooks.md`, `docs/automation-troubleshooting.md`,
  `src/pyforge/herald/webhook.py:19`, `src/pyforge/herald/webhook_host.py:7,72`, `pyproject.toml:60` and
  `tests/unit/test_webhook_live_smoke.py:10`, plus 19.2's `docs/how-to/run-herald-live-backend-locally.md` if it names
  the workflow.
- The memlogs of every Spec `spec-surface-check` names, and `scripts/.spec-surface-baseline.json`.

**Spec:** `planning-artifacts/specs/spec-36-1-the-ci-live-demo-workflow-moves-to-the-archive-and-its-readers-follow.md`
**Given** Story 19.2 has landed, and `.github/workflows/herald-live-demo.yml` is `disabled_manually` with live readers in
the pixi version registry, doctor's catalog and test, the two inventories, the Actions policy comment, herald's docs and
docstrings, and the `bump-pixi-version` description
**When** the file is `git mv`'d to `archive/.github/workflows/herald-live-demo.yml` and every live reader follows
**Then** `pixi-version-check` exits 0 with no site for it. Doctor's *Live webhook host* row proves the host through 19.2's
how-to, `herald-ship-local` and the opt-in smoke test, and the doctor suite passes with the workflow gone from
`_HERALD_NAMED_NON_PACKAGE_PATHS`. No live file names `.github/workflows/herald-live-demo.yml`.
**And** the `bump-pixi-version` description names the registry, not its sites, and `docs/how-to/pixi-tasks.md` is
regenerated. Every Spec `spec-surface-check` names is reconciled and stamped scoped. `pyforge-herald-test`,
`pyforge-doctor-test`, the scripts suite and `pyforge-station-tests` pass.
**Status:** done

## Epic 37: The host's Django pages load without herald installed

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (portal without herald): the
operator's ruling "Mint a herald fix story (Recommended)". One `fix` story, no CAP, no flag. Story 19.2's landing review
found the defect (`DW-herald-19-2-1`, recorded when 19.2 landed as PR #2123): the django-herald portal imports
`pyforge.herald` at module load, so under `platform-dev` the host's URLconf cannot load. Epic 30 (CAP-55, which added
the import) is `done`, so the fix opens this epic.
**HARD boundaries:**
- `src/platform/` never imports `pyforge.*` (pap:AD-2), and `src/platform/config/**`, the settings and
  `django-pyforge`'s portal discovery do not change.
- The herald portal app stays installed: its models, migrations and MCP mount do not move.
- The webhook forward and steward Story 87.1's station-API skip do not change, and neither does herald's behaviour
  with herald installed.

### Story 37.1: The herald portal loads without herald and says why

As the operator running the platform host from `platform-dev`,
I want the host's Django pages to load when herald is not installed, and the herald portal to say why it is missing,
So that one optional station never takes the host's pages or its migrations down.

**Type:** fix • **Effort:** S • **Deps:** S-19.2 • **FR/AD:** `spec-pyforge-herald` CAP-55 (FR-10.4; Story 30.2 added the module-level import at `deck_viewer.py:9`, `7cde96b702`); AD-12 (amended 2026-09-28 (night)); pap:AD-2 (the host never imports `pyforge.*`); steward Story 87.1 as the precedent (skip with one logged reason, not a lazy import); no new CAP, no flag (`spec-feature-flag-governance` Q1: a fix needs none)
**Surface:**
- `src/shared/packages/django-herald/src/django_herald_portal/`: a guard that loads herald by a string name, and
  `urls.py`, `views.py` and `deck_viewer.py` as the guard needs. `deck_twin_routes.py` and `deck_export_routes.py`
  stay as they are; only `pyforge.herald.station_api` loads them, with herald installed.
- `src/shared/packages/pyforge-herald/tests/meta/`: one meta-test that pins the import boundary.
- `src/platform/tests/test_herald_portal_without_herald.py` (new).
- `docs/how-to/run-herald-live-backend-locally.md`: the `--skip-checks` known-issue note and the expected-warning
  sentence only.
- Herald's `deferred-work-ledger.md`: the `DW-herald-19-2-1` row only.
- The memlogs of every Spec `spec-surface-check` names, and `scripts/.spec-surface-baseline.json`.

**Spec:** `planning-artifacts/specs/spec-37-1-the-herald-portal-loads-without-herald-and-says-why.md`
**Given** Story 19.2 has landed, and under `platform-dev` (no herald) `manage.py check` exits 1 with
`ModuleNotFoundError: No module named 'pyforge.herald'` raised at `django_herald_portal/deck_viewer.py:9`
**When** the herald portal's URLconf decides once, through a narrow guard, whether herald is installed, and skips its
pages with one logged reason when it is not
**Then** under `platform-dev` `manage.py check` and `manage.py migrate --plan` exit 0 without `--skip-checks`. In an
interpreter that cannot import `pyforge.herald`, `/` answers 200 and `/stations/` answers its with-herald status (404
on a fresh test database), never a 5xx. Every `/stations/herald/` path answers 404 with the reason, which is logged
once per process.
**And** with herald installed the Story 30.2 tests pass unedited. A herald meta-test in `pyforge-herald-test` pins the
import boundary. The how-to's `--skip-checks` note goes, `DW-herald-19-2-1` closes, every Spec `spec-surface-check`
names is reconciled and stamped scoped, and `platform-ci-local -- --test` passes.
**Status:** done

## Epic 38: django-herald passes the lint gate

Minted 2026-10-11 from the station Dream's Realization log entry of the same date (django-herald lint clean): the
operator's ruling "Gate all, clean herald (Recommended)". One `fix` story, no CAP, no flag. Story 37.1's review found
that no gate lints the `django-*` portal packages. Steward Story 93.1 puts the nine under `lint-types`, each with its own
`[tool.ruff]` table, and lists the ones not yet clean; this epic cleans django-herald and takes it off that list
first. Epics 29, 30 and 37, which shipped the files it touches, are `done`, so the fix opens this epic.
**HARD boundaries:**
- Lint-only edits inside `src/shared/packages/django-herald/src/django_herald_portal/` and the one `django-herald`
  entry in `scripts/lint_types.py`. No other `django-*` package and no other line of `lint_types.py` changes.
- No blanket ignore: the package's `[tool.ruff]` table stays as steward 93.1 lands it, and no file-level `ruff: noqa`
  or new `noqa` is added. The generated migration is never hand-edited.
- With herald installed, the portal behaves exactly as before: Story 30.2's tests and Story 37.1's guard and
  import-boundary tests pass unedited.

### Story 38.1: django-herald is lint-clean and leaves the not-yet-clean list

As the owner of the herald portal,
I want django-herald to pass the lint gate's ruff check and ruff format check, and to leave the not-yet-clean list,
So that a new lint finding in herald's portal fails the gate like one in any `pyforge-*` package.

**Type:** fix • **Effort:** S • **Deps:** — (cross-station gate: steward `93-1-the-lint-gate-covers-the-nine-django-portal-packages-and-its-not-yet-clean-list-only-shrinks`; minted `blocked`, the operator flips it once 93.1 is `done` on `main`) • **FR/AD:** `spec-pyforge-herald` CAP-55 (the capability whose intent names the django-herald portal; Stories 30.2 and 37.1), with CAP-54 (Story 29.2's deck-export projection files); the gate is `spec-pyforge-steward:CAP-153` through steward Story 93.1; no new CAP, no flag (`spec-feature-flag-governance` Q1: a fix needs none) • Dream 2026-10-11 (django-herald lint clean) • operator ruling 2026-10-11 "Gate all, clean herald (Recommended)"
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:**
- `src/shared/packages/django-herald/src/django_herald_portal/`: `deck_export_routes.py`, `deck_export_sync.py`,
  `deck_twin_routes.py`, `deck_viewer.py`, `herald_guard.py`, `apps.py`, `mcp_asgi.py` and
  `management/commands/refresh_deck_exports.py`, for lint only. `deck_twin_routes.py` and `deck_export_routes.py`,
  which Story 37.1 kept unedited, may now change for lint only.
- `scripts/lint_types.py`: the `django-herald` entry of `NOT_YET_CLEAN` only.
- The memlogs of every Spec `spec-surface-check` names (`spec-pyforge-unifying-strategy` governs the portal's files,
  `spec-pyforge-steward` governs `lint_types.py`), and `scripts/.spec-surface-baseline.json`.

**Spec:** `planning-artifacts/specs/spec-38-1-django-herald-is-lint-clean-and-leaves-the-not-yet-clean-list.md`
**Given** steward Story 93.1 has landed, so django-herald carries the nine packages' `[tool.ruff]` table and is listed
in `NOT_YET_CLEAN` for `ruff` and `ruff-format`. Under that table, measured on `2b5e0d649b`, it has five check findings
(I001 in `deck_export_routes.py`, `deck_export_sync.py`, `deck_twin_routes.py` and
`management/commands/refresh_deck_exports.py`; F401 `StoreError` at `deck_twin_routes.py:8`) and three files to
reformat (`deck_viewer.py`, `herald_guard.py`, `refresh_deck_exports.py`). Ruff's own defaults, which the operator's
count of 17 used, add eight unused `noqa` directives (RUF100), TRY004 and DTZ007 in `deck_export_sync.py` and two
RUF012 in the generated migration
**When** each finding is fixed where it lives and django-herald's entry leaves the list
**Then** `ruff check src` and `ruff format --check src` exit 0 from `src/shared/packages/django-herald`, and
`pixi run --frozen -e pyforge-guild lint-types` exits 0 with django-herald reported `ok` on both verbs. The eight stale
`noqa` directives go; DTZ007 is cleared without changing the date read; TRY004 stays as `ValueError`, with its reason
recorded; the two RUF012 stay in the generated migration, which the gate excludes
**And** no blanket ignore, new `noqa` or table change is added; with herald installed, `pyforge-herald-test` (Story
37.1's guard and import-boundary meta-tests, Story 30.2's tests unedited) and `platform-ci-local -- --test` pass; every
Spec `spec-surface-check` names is reconciled and stamped scoped
**Status:** done (steward 93.1 landed on `main` 2026-10-11, PR #2141; flipped from `blocked` under the operator's 2026-10-11 pre-authorization "authorized - flip 38.1 once 93.1 lands")

## Epic 39: The dossier shows which CI surfaces are not live (spec-pyforge-herald CAP-59)

Minted 2026-10-14 from the station Dream's Realization log entries of 2026-10-12 (ci surfaces on the dossier, the seed)
and 2026-10-14 (the same, specced), via `bmad-spec` (CAP-59, FR-11.1; no AD added). Steward's CI pause control plane
(`pyforge-steward:CAP-166`, steward Epic 99) gave every CI surface one registry and one status command whose frozen
JSON names three readers; steward Story 99.3 landed that command on 2026-10-13, and the operator's order of that day
minted the readers, one chain each (`docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` § 5 and § 6; rulings Q1–Q8
of 2026-10-12). This epic number was reserved for the tile on 2026-10-12. **HARD boundaries:**
- Herald reads steward only through the stdout of `pyforge steward ci status --json`, kept as a committed snapshot. No
  herald module, docsite tool or test imports `pyforge.steward`, and nothing herald runs calls `gh`. The verdict is
  steward's; the tile renders it and never re-derives `drift`, `stuck` or `overdue`.
- The `site` env gains no pyforge dependency, `dashboard.yml` stays the one deploy caller (AD-21), and the CI-pause gate
  fragments on its jobs (`pyforge-steward:CAP-166`) are not edited.
- The registry `docs/governance/ci-surfaces.yaml`, the ci-status schema and the `steward ci` duty are steward's and do
  not change here.

### Story 39.1: The dossier tile shows every CI surface that is not live

As a reader of the dossier who cannot see the repository's variables or its Actions tab,
I want one tile that lists every CI surface that is paused, parked, opted out, drifted, stuck or overdue, with its
switch, its dates and its owner, and says when that was captured,
So that what is off in CI, since when and until when is visible where I already look, in steward's own words.

**Type:** feature • **Effort:** S • **Deps:** — (steward Story 99.3, `ci status --json`, is `done` on `main`, merge `7ec2ea85f3`; no blocked gate) • **FR/AD:** spec-pyforge-herald CAP-59 (FR-11.1), extending CAP-11, on CAP-43 and CAP-47 (the dossier as one source, rendered into the site and the artifact) and AD-21; reads `pyforge-steward:CAP-166` • Dream 2026-10-12 and 2026-10-14 (ci surfaces on the dossier) • operator order 2026-10-13
**Flag:** `pyforge.herald.ci_surfaces_tile` (new; minted by this story; tree default off, dev on through the overlay)
**Surface:** `docsite/content/ci-status.json` (the snapshot), `docsite/content/dossier.yml` (the tile's place in the
estate section), `docsite/build.py`, `docsite/templates/blocks.html.j2` (one macro), a docsite tool for the snapshot's
shape and the tile's rows, `docsite/README.md` (the block and the refresh command); a flag module in the herald package
(`src/shared/packages/pyforge-herald/src/pyforge/herald/`); its tests and fixtures under
`src/shared/packages/pyforge-herald/tests/`; `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`,
`docs/governance/flag-inventory/pyforge-herald.md`; `.github/workflows/dashboard.yml` and `docsite-check.yml` (a Guild
step that hands the flag to the `site` build, as CAP-56's does; no `if:` line changes)
**Spec:** `planning-artifacts/specs/spec-39-1-the-dossier-tile-shows-every-ci-surface-that-is-not-live.md`
**Given** steward Story 99.3's `pyforge steward ci status --json` (envelope `{fetched_at, repo, rate_limit, rows[]}`,
`$id: urn:local-recipes:pyforge-steward:ci-status-schema`), and a dossier whose estate section says nothing about the
pipeline that lands it
**When** the dossier builds with `pyforge.herald.ci_surfaces_tile` on, from a committed snapshot of that output at
`docsite/content/ci-status.json`
**Then** `pixi run -e site site-check` exits 0 and the built dossier (site page and artifact build) holds one tile line
per surface whose verdict is not `live`, with its id, verdict, switch, `paused_since`, `review_by` with days left or
overdue, owner and detail, ordered `drift`, `stuck`, `overdue`, `paused`, `paused-manually`, `opt-in-off`, `retired`
(an unknown verdict after those, never dropped); an all-live snapshot renders one all-live line; the tile names the
snapshot's `fetched_at`; extra keys are ignored
**And** a snapshot missing `fetched_at` or `rows`, a row missing `id` or `verdict`, or (flag on) no snapshot makes
`site-check` exit 1 naming the file and the row; with the flag off no tile renders and no other dossier block changes;
`pixi run -e site pages-check` exits 0; a contract test reads steward's shipped schema file as data and reds when its
verdict enum differs from the tile's order; an import-boundary test finds no `pyforge.steward` import in herald or
docsite code; `pyforge-herald-test` is green, its flag test running the key in both states with `flag_states`
**Status:** done

## Epic 40: The docs site and the herald pages share one menu (spec-pyforge-herald CAP-58)

Minted 2026-10-12 from the station Dream's Realization log entry of the same date (the docs home leads to the herald
pages), via `bmad-spec` (CAP-58, FR-8.6, AD-21 amended). Since the unified Pages artifact the root is the docs shelf and
herald's pages live under `/herald/`, but the docs home links none of them, and herald's menu has no way back. Operator
rulings 2026-10-12: "Sidebar group + top menu (Recommended)", "Herald (Recommended)", "Seed on herald Dream
(Recommended)". Epic 39 stays reserved by `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` (the CI surfaces tile).
**HARD boundaries:**
- One navigation list, `docsite/content/site.yml`. The docs site reads it as data at build time and never imports
  herald code (AD-21 amended).
- No page moves and no `/herald/` path changes. The quadrant order still comes from `docs/map.yaml`.
- Every menu link is built from the configured base path, so it resolves on every host (CAP-56). `pages-check` and the
  docs validators stay the gates.

### Story 40.1: The docs home links the herald pages from its left menu and a shared top menu

As a reader who lands on the Pages root,
I want a Herald group in the docs left menu and one top menu on every docs and herald page,
So that I can reach the dossier, the infographics, the decks and the Kedro-Viz pipelines in one click, and get back to the docs from any herald page.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-58 (FR-8.6; AD-21 amended), on CAP-52 (the docs site) and CAP-56 (the second host) • Dream 2026-10-12 (the docs home leads to the herald pages) • operator rulings 2026-10-12
**Flag:** none — `flag-exempt: docs-only` (`spec-feature-flag-governance` Q2): the documentation site's own navigation, with no station CLI verb, portal or runtime path
**Surface:** `docsite/content/site.yml` (a Docs entry); `docsite/templates/shell_page.html.j2` (Docs first); `docs-site/scripts/sidebar_from_map.py` and its generated `docs-site/src/sidebar.generated.json` (the Herald group after the quadrants); `docs-site/astro.config.mjs` and a Starlight `Header` override under `docs-site/src/components/` (the top menu); `docsite/tools/assemble_pages.py` or its check (every menu href resolves); their tests
**Spec:** `planning-artifacts/specs/spec-40-1-the-docs-home-links-the-herald-pages-from-its-left-menu-and-a-shared-top-menu.md`
**Given** the live site on 2026-10-12, where the docs root's left menu has four groups (Tutorials, How-to, Reference, Explanation), its header has no navigation, and among herald pages it links only two how-tos; herald's top menu (`docsite/content/site.yml`: Overview, Dossier, Infographics, Decks, with Kedro-Viz as a neighbour) has no link to the docs
**When** a reader opens any docs page or any herald page, on the public host or a second host
**Then** the docs left menu lists Tutorials, How-to, Reference, Explanation, Herald, with Herald holding Overview, Dossier, Infographics, Decks and Kedro-Viz; every docs and herald page shows the top menu Docs, Overview, Dossier, Infographics, Decks, Kedro-Viz; every href resolves to a file in the artifact under the configured base path
**And** a new entry in `site.yml`'s list appears in both menus with no other edit, and `pages-check` exits 1 when a menu link does not resolve (mutation: a broken href, the Herald group dropped, a hardcoded `/local-recipes/` base under a fixture second-host base)
**Status:** done

## Epic 41: Pages hygiene before the rework (fix under spec-pyforge-herald CAP-52 and CAP-44; no CAP)

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M1),
via `bmad-spec`. The trigger and cost half of M1 is steward's (`pyforge-steward:CAP-168`, Story 102.1: the path filter,
`fetch-depth: 1`, the sparse checkout, the schedule); this epic is the herald half: the defects the analysis found on
the way and the one ritual the operator ruled in. **HARD boundaries:**
- A fix: no CAP, no FR, no flag. No page moves and no URL changes.
- `docs/MAP.md` is doctor's (`pyforge-doctor:CAP-90`, Story 48.1) and is not edited here; the docs pages this story
  corrects are shelf pages governed by `docs/map.yaml`, named in the memlog reconcile.
- The redirects stay (operator ruling 2026-10-13); nothing under `/herald/` changes path.

### Story 41.1: The Pages hygiene before the rework

As a reader of the live dossier and of the repository's docs,
I want the dossier to render its code spans without stray bytes, the docs to describe the deploy as it is, and the
dossier artifact's refresh to be a written step,
So that M2 and M3 start from a site whose known defects are gone and whose prose is true.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** fix under spec-pyforge-herald CAP-52 (the docs site) and CAP-44 (the dossier is the source), on AD-21 • Dream 2026-10-13 (the Pages deployment, redesigned)
**Flag:** none — a fix (`spec-feature-flag-governance` Q1)
**Surface:** `docsite/build.py` (`md_inline`), `docsite/content/dossier.yml` (one escape), `docsite/tools/import_artifact.py` (deleted) and its mention in `docsite/README.md`, which also gains the refresh ritual; `docs/index.md`; `docs/reference/github-workflows.md`; `docs/explanation/enterprise-deployment.md`; `docs/dreams/design-sync-loop.md`; `src/prototype/packages/pyforge-atlas-kedro-viz/README.md`; herald unit tests
**Spec:** `planning-artifacts/specs/spec-41-1-the-pages-hygiene-before-the-rework.md`
**Given** `md_inline` lifts escapes into NUL-delimited slots before code spans, so `` `/stations/\*/mcp` `` at `dossier.yml:1151` renders two NUL bytes on `/herald/dossier/` and in the artifact render (measured 2026-10-13); `import_artifact.py` (302 lines, the 2026-09-13 one-time migration) is dead; `docs/index.md` links `dreams/pyforge-herald.md`, a path the shelf loader excludes; `docs/reference/github-workflows.md` and `docs/explanation/enterprise-deployment.md` describe the retired Guildhall deploy; two tracked files reference pre-2026-10-08 root URLs
**When** the story lands
**Then** `md_inline` restores slots until none remains, a regression test renders an escape inside a code span to its literal text with no `\x00`, and `grep -c $'\x00'` over the built `herald/dossier/index.html` and `herald/artifact/dossier.html` is 0; the needless escape is gone from `dossier.yml`; `import_artifact.py` is deleted and `docsite/README.md` names the refresh ritual (rebuild `dist/artifact/dossier.html`, republish "The PyForge Dossier" at session close) in place of the migration; `docs/index.md` links `/herald/`; the two docs pages describe the unified artifact and its one deploy caller; the two old-root references point at `/herald/infographics/` and `/dashboard/kedro-viz/`
**And** `pixi run -e site pages-check`, `pixi run -e site docs-site-validate` and `pyforge-herald-test` are green; `spec-surface-check` exits 0 after the memlog reconcile names each path
**Status:** done

## Epic 42: The Pages site shows the fleet and the guild, and builds for any host without a flag (spec-pyforge-herald CAP-60)

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M2),
via `bmad-spec` (CAP-60, FR-12.1..FR-12.3; AD-21 amended). The workflow half of M2 is steward's (`pyforge-steward:CAP-168`,
Epic 102: `pages.yml` in upstream shape, the no-op skip, the six-hourly schedule, the artifact download, the release
zip) and the producer is atlas's (`pyforge-atlas:CAP-62`, Story 30.1); this epic is what herald renders from what they
hand it. **HARD boundaries:**
- Herald reads other stations only as data a Guild step of steward's workflow writes into a build input (CAP-59's
  shape): no herald module or docsite tool imports `pyforge.steward`, and nothing herald runs calls `gh`. The `site` env
  gains no pyforge dependency.
- Nothing on a Pages page is live (AD-21, the placement rule). Each status page names its snapshot time and links the
  live view on Lane 1.
- `pages.yml` is steward's file; a herald story may name the input it needs and the Guild step that writes it, never edit
  the workflow.

### Story 42.1: The fleet board and guild status pages render at build

As an operator, a developer or a reader of the site,
I want `/status/` to show every station's epics and stories and `/status/ci/` every CI surface's verdict, as of the
last deploy,
So that the holistic view the operator asked for exists where the docs and the dossier already live.

**Type:** feature • **Effort:** M • **Deps:** steward 102.2 (the Guild step that writes `fleet-status.json` into the build input) • **FR/AD:** spec-pyforge-herald CAP-60 (FR-12.1), extending CAP-59 (the `ci-status.json` snapshot and its tile) and CAP-58 (the shared menu), on AD-21 amended
**Flag:** `pyforge.herald.status_pages` (new; minted by this story; tree default off, dev on through the overlay)
**Surface:** `docs-site/src/lib/status.ts` (amended 2026-10-15 in place: herald Story 43.7 retired `docsite/`; this list names what replaced the mint-time `docsite/build.py`, the two Jinja page templates, the `docsite/content/fleet-status.json` input and `docsite/content/site.yml`'s nav list; the board, the attention note and the guild rows live here), `docs-site/src/pages/status/[...index].astro`, `docs-site/src/pages/status/ci/[...index].astro`, `docs-site/src/content/fleet-status.json` (the build input, gitignored; a fixture under herald's tests), `docs/map.yaml` (the `status` section, so CAP-58's menus gain it), `src/shared/packages/pyforge-herald/src/pyforge/herald/status_pages.py` (the flag module), `src/shared/packages/pyforge-herald/src/pyforge/herald/pages_env.py` (the flag's export to the build), tests and fixtures under `src/shared/packages/pyforge-herald/tests/`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `docs/governance/flag-inventory/pyforge-herald.md`
**Spec:** `planning-artifacts/specs/spec-42-1-the-fleet-board-and-guild-status-pages-render-at-build.md`
**Given** eight tracked `sprint-status-ledger.yaml` files (1,433 stories, 1,410 done on 2026-10-14), `sprint-ledger-query --format json` (steward) that reads them, and CAP-59's committed `ci-status.json` snapshot
**When** the site builds with `pyforge.herald.status_pages` on and a `fleet-status.json` input present
**Then** `status/index.html` shows one row per station (epics, done/total, in progress, backlog, blocked, a bar whose width is done over total), an attention block listing each `blocked` and `backlog` key, the snapshot time and a link to Lane 1 `/console/`; `status/ci/index.html` lists every row of the snapshot with id, verdict, switch, `paused_since`, `review_by`, owner and detail, ordered as CAP-59's tile orders them; both pages carry the shared top menu, which gains Status (amended 2026-11-01 in place: each page carries one live-view link to `lane1.href` only when it is an absolute `http(s)` URL and none otherwise, so with `lane1.href` still `/console/` no page links Lane 1; spec-42-1 AC3 as its 2026-10-15 re-review amended it, spec-pyforge-herald memlog ruling of 2026-10-15, operator row `DW-herald-42-1-1`; EGM audit HER-D-C2)
**And** `pages-check` exits 1 on an input missing `stations` or a station missing `done` or `total`, naming the file; with the flag off no `/status/` page renders and no other page changes; a fixture with the 2026-10-14 counts renders the bar widths 99, 100, 100, 99, 98, 100, 95, 100 for atlas, doctor, herald, marshal, mason, scribe, steward, warden; an import-boundary test finds no `pyforge.steward` import in herald or docsite code; `pyforge-herald-test` is green with the flag test running both states
**Status:** done

### Story 42.2: The Kedro-Viz mount is an artifact handoff that tolerates absence

As a reader of the pipelines page,
I want `/dashboard/kedro-viz/` to show the real export with its commit and date when atlas has published one, and the
site to build and say nothing about it when none exists,
So that a paused producer never breaks the site and a stale export can no longer hide its age.

**Type:** feature • **Effort:** S • **Deps:** steward 102.4 (downloads `kedro-viz-export` into the build input), atlas 30.1 (produces it with a `manifest.json`) • **FR/AD:** spec-pyforge-herald CAP-60 (FR-12.2), on AD-21 and AD-23
**Flag:** none — `flag-exempt: docs-only` (`spec-feature-flag-governance` Q2): the documentation site's own build assembly; no CLI verb, portal or runtime path
**Surface:** `docsite/tools/assemble_pages.py` (`_copy_dashboard`, `_ensure_kedro_viz_redirect`, the nav), `docsite/content/site.yml` (the Kedro-Viz neighbour becomes conditional), `docsite/templates/shell_page.html.j2`, tests and a fixture export with a manifest under herald's tests
**Spec:** `planning-artifacts/specs/spec-42-2-the-kedro-viz-mount-is-an-artifact-handoff-that-tolerates-absence.md`
**Given** `assemble_pages.py` copies `docs/dashboard/` into `/dashboard/` and exits 1 when `dashboard/kedro-viz/index.html` is missing, and the committed export (11 MB, 215 files, 2026-08-15) leaves git under atlas Story 30.1
**When** the site builds with a downloaded export (a tree plus `manifest.json` naming commit, date and kedro-viz version) in the build input, and again with none
**Then** with the export the mount is written under `/dashboard/kedro-viz/`, the `/kedro-viz/` redirect exists, and the pipelines page and the nav tile name the manifest's commit and date; with no export the build exits 0, no `/dashboard/kedro-viz/` path and no `/kedro-viz/` redirect are written, and no page links them
**And** `pages-check` exits 1 on an export whose `manifest.json` is missing or lacks `commit` or `date`; `pyforge-herald-test` is green
**Status:** done (landed with atlas 30.1 in PR #2236, merge 10ed86d0bc, 2026-10-15)

### Story 42.3: The second host needs no flag

As the maintainer of the enterprise copy of this repository,
I want the Pages build to take its site URL and base path from `actions/configure-pages` on every host with nothing to
flip,
So that the air-gapped host runs the same workflow as the public one and the flag, its reader and its how-to step
can go.

**Type:** feature • **Effort:** S • **Deps:** steward 102.5 (drops the host-env workflow step and feeds `SITE_URL` from `configure-pages` outputs) • **FR/AD:** spec-pyforge-herald CAP-60 (FR-12.3, amending FR-10.5 / CAP-56), on AD-21
**Flag:** none — `flag-exempt: flag-infrastructure` (`spec-feature-flag-governance` Q2): the story retires a flag
**Surface:** `docs-site/scripts/pages.mts` (amended 2026-10-15 in place: herald Story 43.7 retired `docsite/`; `pages.mts` now does what the mint-time `docsite/tools/pages_site_url.py`, unconditional and renamed from `pages_second_host.py` so nothing named the retired key, and its importer `docsite/tools/assemble_pages.py` did here: the site URL from `configure-pages` with no flag), `docsite/tools/export_pages_host_env.py` (deleted), `src/shared/packages/pyforge-herald/src/pyforge/herald/pages_host.py` (deleted or emptied of the flag reader), their tests, `src/platform/config/flags.json` and `flag-overlays.json` (the key removed), `docs/governance/flag-inventory/pyforge-herald.md`, `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md` (step 4 removed)
**Spec:** `planning-artifacts/specs/spec-42-3-the-second-host-needs-no-flag.md`
**Given** CAP-56's build reads `PAGES_HOST_BASE_URL` and `PAGES_HOST_BASE_PATH` only when `pyforge.herald.pages_second_host` is on, through `export_pages_host_env.py` run from the Guild env, and the how-to tells the enterprise copy to flip the flag in `flags.json`
**When** steward Story 102.5 has removed the host-env step and this story lands
**Then** `pages_second_host.py` combines the two `configure-pages` values into `SITE_URL` whenever both are set and falls back to the public github.io URL otherwise, with no flag read; `pages_host.py`'s flag reader, `export_pages_host_env.py` and the `pyforge.herald.pages_second_host` key in `flags.json` and `flag-overlays.json` are gone and the flag inventory regenerates; the how-to has no flag step (amended 2026-11-01 in place, as its Surface line: `docs-site/scripts/pages.mts` combines the two `configure-pages` values into `SITE_URL` with no flag read; the mint-time `pages_second_host.py` was renamed `pages_site_url.py` and then retired with `docsite/` by herald Story 43.7; EGM audit HER-D-R5, HER-D-C4)
**And** `pages-check` with `PAGES_HOST_BASE_URL=https://pages.ghe.example PAGES_HOST_BASE_PATH=/org/local-recipes` builds every href under that base and CAP-56's origin check still passes; `grep -rn pages_second_host` over tracked files finds nothing; `pyforge-herald-test` and `flag-gate-check` are green (amended 2026-11-01 in place, as its Surface line: the absence check is scoped by inclusion, `git grep -l pages_second_host -- src scripts docs-site .github docs/how-to docs/governance/flag-inventory pixi.toml ':(exclude)src/shared/packages/pyforge-herald/tests/meta/test_pages_site_url.py' ':(exclude)scripts/.spec-surface-baseline.json'` exits 1, verified at `03a7aff5d9`; the planning record and the Dream keep the flag's history by design, and spec-42-3 AC5 stays the dated record; EGM audit HER-D-R5, HER-D-C4)
**Status:** done

### Story 42.4: The status pages pin their snapshot lines

As an operator or a reader of the Pages site who cannot see the repository's variables or its Actions tab,
I want the built guild status page and the dossier's CI surfaces tile pinned by tests to name when their snapshot was
captured, and the guild page to say that nothing on it is live,
So that a stale `ci-status.json` snapshot can never render as current while `pages-check` and herald's suite stay green.

**Type:** fix • **Effort:** S • **Deps:** — (no story gate; it may ride the fleet audit's landing PR or follow it) • **FR/AD:** spec-pyforge-herald CAP-59 (FR-11.1) and spec-pyforge-herald CAP-60 (FR-12.1), on herald:AD-21 (nothing on a Pages page is live); a fix, no new CAP • EGM audit 2026-11-01 (marshal Story 113.7; cluster HER-K4: HER-M-Z4, HER-M-D4, HER-M-C4, HER-M-C5, HER-M-D6) • operator ruling 2026-11-01 (`ci-status.json` stays an operator refresh at each pause and resume; the story asserts only the rendered lines)
**Flag:** none — a fix (`spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` (the built-site assertions), `docs-site/src/pages/status/ci/[...index].astro` and `docs-site/src/lib/dossier-blocks.ts` (the lines pinned; edited only if a pinned line does not render as stated)
**Spec:** `planning-artifacts/specs/spec-42-4-the-status-pages-pin-their-snapshot-lines.md`
**Given** `main` at `03a7aff5d9`, where `status/ci/index.html` renders "Snapshot captured" with a `<time>` element holding the snapshot's `fetched_at` and the sentence "nothing on this page is live", and the dossier's `ci_surfaces` tile renders "Snapshot captured at <fetched_at>", but no built-site test asserts any of the three lines; and the committed `docs-site/src/content/ci-status.json` (`fetched_at` 2026-10-14) that both read
**When** `test_one_generator.py`'s `built` fixture builds the tracked tree with `pyforge.herald.status_pages` and `pyforge.herald.ci_surfaces_tile` on (`PYFORGE_STATUS_PAGES=1`, `PYFORGE_CI_SURFACES_TILE=1`)
**Then** a test asserts that `status/ci/index.html` carries exactly one `<time datetime="F">F</time>` inside its "Snapshot captured" line, where F is `ci-status.json`'s `fetched_at` read from the file, and the sentence "nothing on this page is live"; a test asserts that `herald/dossier/index.html` and the artifact build `herald/artifact/dossier.html` each carry "Snapshot captured at F" exactly once
**And** each mutation fails its test and is restored afterwards: the `<time>` element or the not-live sentence dropped from `docs-site/src/pages/status/ci/[...index].astro`, the soft-note line dropped from the `ci_surfaces` case of `docs-site/src/lib/dossier-blocks.ts`; the story neither refreshes nor edits `ci-status.json`; under `HERALD_DOCS_SITE_REQUIRED=1` the new tests run, never skip; `pixi run --frozen -e pyforge-herald pyforge-herald-test-built` exits 0
**Status:** done

## Epic 43: One generator renders the whole Pages site (spec-pyforge-herald CAP-61)

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M3),
via `bmad-spec` (CAP-61, FR-12.4..FR-12.5; AD-23 added). The target is the holistic site the operator described on
2026-10-13 (Docs, Overview, Dossier, Infographics, Decks, Pipelines, Dashboards, fleet and guild status, Changes), built
by Astro alone from tracked files, Guild-step inputs and downloaded artifacts, with `docsite/` gone at the end. The
operator approved a design preview of the home and the fleet board on 2026-10-14. **HARD boundaries:**
- One generator (AD-23): every new page is an Astro page, component or content collection under `docs-site/src/`; no
  new template language, renderer or copy step. The five files vendored from BMAD-METHOD stay hash-pinned.
- Every URL the 2026-10-13 artifact served keeps working; the 44 legacy redirects stay (operator ruling 2026-10-13);
  `docs/` never moves; no third-party origin loads (AD-21).
- The Jinja path stays behind `pyforge.herald.pages_one_generator` until Story 43.7 retires both; each story's golden
  or parity test compares the two paths while both exist.
- `docs/map.yaml` `sections:` is doctor's (`pyforge-doctor:CAP-90`, Story 48.1); Story 43.7 makes the generator read it.

### Story 43.1: Astro renders the dossier from dossier.yml

As a reader of the dossier,
I want the same dossier, rendered by the docs site's generator from the same YAML,
So that the dossier and the shelf share one build, one search and one theme.

**Type:** feature • **Effort:** L • **Deps:** 41.1 • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.4), on CAP-44 (the dossier is the source), AD-23
**Flag:** `pyforge.herald.pages_one_generator` (new; minted by this story; tree default off, dev on through the overlay; selects the Astro path for `/herald/dossier/` and, as later stories land, the rest of `/herald/`)
**Surface:** `docs-site/src/content.config.ts` (a `dossier` collection whose loader reads `docsite/content/dossier.yml` in place), `docs-site/src/components/dossier/*.astro` (one component per block type: `lede`, `prose`, `h3`, `table`, `callout`, `finding`, `stats`, `quote`, `relations`, `lattice`, `engines`, `chips`, `note`, `verify`), `docs-site/src/pages/herald/dossier/index.astro`, an inline-markdown helper in TypeScript with the `md_inline` vocabulary, `docsite/tools/assemble_pages.py` (skips the Jinja dossier when the flag is on), tests (a golden DOM comparison per block type), a flag module in the herald package, `flags.json`, `flag-overlays.json`, the flag inventory
**Spec:** `planning-artifacts/specs/spec-43-1-astro-renders-the-dossier-from-dossier-yml.md`
**Given** `dossier.yml` (1,434 lines, 12 sections, 14 block types) rendered by `docsite/templates/blocks.html.j2` and `build.py`, and a docs site on Astro 7.2 / Starlight 0.42 that renders only the four quadrants
**When** the site builds with `pyforge.herald.pages_one_generator` on
**Then** `/herald/dossier/` is an Astro page whose sections and blocks come from the `dossier` collection; for every block type a golden test renders one fixture block through the Jinja macro and through the Astro component and finds the same text content and the same block order; the inline vocabulary (`` `code` ``, bold, em, link, `<<arrow>>`, backslash escapes) renders alike, an escape inside a code span included; the page carries `data-pagefind-body`
**And** with the flag off the Jinja dossier renders as before and no Astro dossier page is emitted; `pages-check` exits 0 in both states; `pyforge-herald-test` is green with the flag test running both states
**Status:** done

### Story 43.2: The overview, gallery and deck family pages are Astro pages

As a reader of the herald pages,
I want the overview, the infographic gallery and each deck family page rendered by the one generator with the same
content, downloads and stamps,
So that CAP-35's and CAP-53's pages need no second renderer.

**Type:** feature • **Effort:** M • **Deps:** 43.1 • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.4), on CAP-35 (the family is browsable and downloadable), CAP-53 (one current version per export), CAP-55 (the HTML twin), AD-23
**Flag:** `pyforge.herald.pages_one_generator` (shared with 43.1)
**Surface:** `docs-site/src/pages/herald/index.astro`, `docs-site/src/pages/herald/infographics/index.astro`, `docs-site/src/pages/herald/decks/index.astro` and `decks/[slug].astro`, loaders over `presentations/*/project/*Infographic standalone.html`, `presentations/<slug>/facts.yaml` and the current exports (`pyforge.herald.deck_versions`' rule, read as data), `docsite/content/site.yml` (the infographic include and override lists, read in place), tests
**Spec:** `planning-artifacts/specs/spec-43-2-the-overview-gallery-and-deck-family-pages-are-astro-pages.md`
**Given** `build.py` renders `herald/index.html`, `herald/infographics/index.html` and one `herald/decks/<slug>/index.html` per family (ten on 2026-10-14) with each export's etag and tree stamp
**When** the site builds with the flag on
**Then** the three page kinds are Astro pages: the gallery lists the ten infographics in `site.yml`'s order with their titles and lazy previews; each family page shows the poster, the Infographic Deck and the Executive Summary in view and offers the PPTX and Marp sources as downloads, each stamped as today; a parity test compares the set of links and download names per family between the two paths
**And** the published twins are copied, never edited (the backbar is injected by the wrapper page, not into the file); with the flag off nothing changes; `pages-check` and `pyforge-herald-test` are green
**Status:** done

### Story 43.3: Astro assembles the artifact: mounts, redirects and search

As the owner of the build,
I want the mounts, the redirects, the origin rule and the search index to be Astro configuration and one small check,
So that `assemble_pages.py`'s 720 lines have nothing left to do.

**Type:** feature • **Effort:** M • **Deps:** 43.2, 42.2 • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.4), on AD-21 (zero third-party origins, one artifact) and AD-23
**Flag:** `pyforge.herald.pages_one_generator` (shared with 43.1)
**Surface:** `docs-site/astro.config.mjs` (`redirects` from `docs-site/redirects.json`: the 44 legacy paths and `/kedro-viz/`), `docs-site/public/` population (twins, downloaded exports) by a small script, a Pagefind configuration that indexes herald pages, one origin allowlist check (every absolute URL in html, css and js shares the configured origin) and a `Content-Security-Policy` meta on herald pages, tests
**Spec:** `planning-artifacts/specs/spec-43-3-astro-assembles-the-artifact-mounts-redirects-and-search.md`
**Given** `assemble_pages.py` mounts `/herald/` and `/dashboard/`, writes 44 redirect stubs and a `/kedro-viz/` redirect, walks every in-artifact link and scans every HTML, CSS and JS file for a third-party origin
**When** the site builds with the flag on
**Then** every redirect path in `redirects.json` resolves to its `/herald/` or `/dashboard/` target in the built artifact, a collision between a redirect and a page fails the build naming the path, the twins and exports are served from `publicDir`, the Pagefind index contains a dossier page and a deck family page, and the origin check (under 40 lines) finds no absolute URL off the configured origin, the vendored Kedro-Viz bundle exempted by name as today
**And** `pages-check` exits 1 when a planted twin names `fonts.googleapis.com`; `docs-site-validate` is green; `pyforge-herald-test` is green
**Status:** done

### Story 43.4: Fonts and theme come from one design system

As a reader switching between the docs and the dossier,
I want one typography, one colour system and one dark mode across every prefix,
So that the site reads as one place and no font file is a hand-vendored artifact.

**Type:** feature • **Effort:** S • **Deps:** 43.1 • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.4), on AD-21 (zero third-party origins) and the Story 31.3 vendoring it replaces
**Flag:** `pyforge.herald.pages_one_generator` (shared with 43.1)
**Surface:** `docs-site/package.json` (`@fontsource/big-shoulders-display`, `@fontsource/ibm-plex-sans`, `@fontsource/ibm-plex-mono`, `@fontsource/archivo`, `@fontsource-variable/archivo`), a shared stylesheet mapping the dossier's tokens onto Starlight's theme variables with dark mode, `docsite/assets/fonts/` (retired with the Jinja path in 43.7; unused by the Astro path from here), tests
**Spec:** `planning-artifacts/specs/spec-43-4-fonts-and-theme-come-from-one-design-system.md`
**Given** Story 31.3 vendored 25 `woff2` files with a hand-written sha256 table so no herald page loads Google Fonts, and the herald pages carry their own stylesheet beside Starlight's
**When** the site builds with the flag on
**Then** every herald page loads its faces from `@fontsource` imports bundled by Astro, the computed `font-family` of the dossier's headings and body match the Jinja path's, dark mode follows Starlight's theme toggle on herald pages, and the origin check finds no font loaded from another origin
**And** the five vendored upstream files are byte-identical to their recorded hashes; `pages-check` and `pyforge-herald-test` are green
**Status:** done

### Story 43.5: Every number is measured, and every page says what built it

As a reader who trusts a number only when it is current,
I want each dossier stat to be measured at build, each section to say when its prose was last measured, and each page
to name the commit and run that built it,
So that a stale site tells on itself and the 17 drifted claims of 2026-10-13 cannot recur.

**Type:** feature • **Effort:** M • **Deps:** 43.1 • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.5), on CAP-44 (the dossier is the source) and CAP-11 (progress visibility)
**Flag:** `pyforge.herald.pages_one_generator` (shared with 43.1)
**Surface:** `docsite/tools/verify_claims.py` (an `--emit` mode writing the measured values as JSON, read by the dossier loader), `dossier.yml` (a `measured:` date per section; the `check:` stats keep their keys and lose their hand-typed values), a footer component (`GITHUB_SHA`, build time, `GITHUB_RUN_ID` from the environment, placeholders locally), the site-verify task (advisory, unchanged in CI), tests
**Spec:** `planning-artifacts/specs/spec-43-5-every-number-is-measured-and-every-page-says-what-built-it.md`
**Given** `verify_claims.py` compares hand-typed stat values against the tree and reported 17 drifted claims on 2026-10-13 as a `continue-on-error` step nobody reads
**When** the site builds with the flag on
**Then** every stat with a `check:` key shows the measurer's value, a stat without `check:` shows its typed value, each dossier section shows "measured on <date>" from its `measured:` field, and every page's footer names the first seven characters of `GITHUB_SHA`, the build time and the run id (or `local build` when unset)
**And** a fixture tree with a known line count renders that count; `site-verify` reports 0 drifted claims on the built page; `pages-check` and `pyforge-herald-test` are green
**Status:** done

### Story 43.6: Agents and the changes feed read the site

As an agent or a reader following the factory,
I want `/llms.txt`, `/llms-full.txt` and `/facts.json` at the root, a `/changes/` page with an RSS feed, and
`/status/runs/`,
So that the site serves machines as well as people and Herald's Moments 2 to 4 have a public surface.

**Type:** feature • **Effort:** M • **Deps:** 43.1, 42.1, steward 102.2 (the Guild steps that write `changes.json`, `marshal-status.json` and `herald-progress.json` into the build input) • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.5), on CAP-11 (progress), CAP-13 (success) and AD-23
**Flag:** `pyforge.herald.pages_one_generator` (shared with 43.1)
**Surface:** `docs-site/` (`starlight-llms-txt` or an equivalent emitting `/llms.txt` and `/llms-full.txt` over the shelf and the herald pages), `docs-site/src/pages/facts.json.ts` (the union of `presentations/*/facts.yaml`), `docs-site/src/pages/changes/index.astro` and `rss.xml.ts` (`@astrojs/rss`) over a `changes.json` input (merge subjects to `main` in the last 30 days, until a CalVer tag exists), `docs-site/src/pages/status/runs/index.astro` over `marshal-status.json` and `herald-progress.json`, tests and fixtures
**Spec:** `planning-artifacts/specs/spec-43-6-agents-and-the-changes-feed-read-the-site.md`
**Given** the repo hand-maintains `*-llms-full.md` catalogues, has zero version-shaped tags among 731, and publishes nothing about what landed or what a run cost
**When** the site builds with the flag on and the three inputs present
**Then** `/llms.txt` lists every shelf and herald page with its URL and `/llms-full.txt` holds their text; `/facts.json` is valid JSON holding one object per deck family; `/changes/` lists the input's merges newest first with date, station and subject and `/changes/rss.xml` validates as RSS 2.0 with the same items; `/status/runs/` shows one row per loop home from `marshal-status.json` and the latest progress record per station from `herald-progress.json`, each page naming its snapshot time
**And** with an input missing the page says so in one line and the build exits 0; a fixture with five merges renders five items; `pages-check` and `pyforge-herald-test` are green
**Status:** done

### Story 43.7: docsite/ retires and one generator remains

As the foundry that rebuilds this surface from its Spec,
I want the Jinja renderer, the assembler, the templates, the second build path and the `docsite/` directory gone, the
dossier content living beside the generator that renders it, and the nav read from doctor's registry,
So that one generator and under 300 lines of bespoke Python describe the whole site.

**Type:** feature • **Effort:** M • **Deps:** 43.2, 43.3, 43.4, 43.5, 43.6, doctor 48.1 (`docs/map.yaml` `sections:`) • **FR/AD:** spec-pyforge-herald CAP-61 (FR-12.4), AD-23; retires the `pyforge.herald.pages_one_generator` flag
**Flag:** none — `flag-exempt: flag-infrastructure` (`spec-feature-flag-governance` Q2): the story retires the flag that gated Epic 43
**Surface:** `docsite/` (deleted: `build.py`, `tools/assemble_pages.py`, `tools/verify_claims.py` moves to `docs-site/scripts/`, the templates, `assets/fonts/`, `README.md` folded into `docs-site/README.md`), `docsite/content/*.yml` moved to `docs-site/src/content/`, `docs-site/scripts/sidebar_from_map.py` (reads `docs/map.yaml` `sections:` for the Herald, Status, Pipelines, Dashboards and Changes entries; the `site.yml` nav list retires), `pixi.toml` (`site`, `site-check`, `site-verify`, `site-serve` retire; `pages-build`/`pages-check` stay), `flags.json`, `flag-overlays.json`, the flag inventory, `spec-pyforge-herald` `surface:` (`docsite/**` leaves), `scripts/.spec-surface-baseline.json`, `AGENTS.md` (the `docsite/content/dossier.yml` citation moves), tests
**Spec:** `planning-artifacts/specs/spec-43-7-docsite-retires-and-one-generator-remains.md`
**Given** Stories 43.1 to 43.6 render every herald page through Astro behind the flag, and doctor Story 48.1 has given `docs/map.yaml` its `sections:` list
**When** the story lands
**Then** `docsite/` does not exist; the dossier and site content live under `docs-site/src/content/`; the nav of every prefix comes from `docs/map.yaml`; no `site`, `site-check`, `site-verify` or `site-serve` task remains and `pages-check` is the one build check; the flag and its reader are gone; `wc -l` over `docs-site/**/*.py` is under 300; the five vendored files keep their hashes
**And** the built artifact holds every URL the 2026-10-13 artifact held plus the new prefixes (CAP-61's success list); `AGENTS.md` cites the dossier at its new path; `spec-surface-check`, `governance-currency`, `pages-check`, `docs-site-validate` and `pyforge-herald-test` exit 0; `scribe`'s instruction-surface parity test is green
**Status:** done

## Epic 44: Every docs page renders its body and its links resolve (fix under spec-pyforge-herald CAP-52; no CAP)

Minted and fixed 2026-10-14 from the station Dream's Realization log entry of the same date (every docs page is empty).
The docs shelf on Pages published 70 pages with empty bodies from 2026-10-08: the shelf loader stored each page's
markdown and never rendered it, and no check read a shelf body or walked a shelf link. **HARD boundaries:**
- A fix: no CAP, no FR, no flag. No page moves; every URL stays.
- The five files already vendored from BMAD-METHOD stay byte-identical; the two link plugins added here are vendored
  byte-identical at the same recorded commit and pinned. Local link behaviour lives in a local plugin, never in a
  vendored file (Story 41.1's review).
- No third-party origin loads on any page (herald:AD-21).

### Story 44.1: Every docs page renders its body and its links resolve

As a reader of the docs shelf on Pages,
I want each page to show the text its markdown file holds, with links that go somewhere,
So that the documentation site documents something.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** fix under spec-pyforge-herald CAP-52 (the docs site), on herald:AD-21 (zero third-party origins, one artifact) • Dream 2026-10-14 (every docs page is empty) • operator ask in session
**Flag:** none — a fix (`spec-feature-flag-governance` Q1)
**Surface:** `docs-site/src/loaders/shelf-docs-loader.ts`, `docs-site/src/lib/shelf.mjs` (new), `docs-site/src/rehype-shelf-links.js` (new, local), `docs-site/src/rehype-markdown-links.js` and `docs-site/src/rehype-base-paths.js` (new, vendored byte-identical), `docs-site/astro.config.mjs`, `docs-site/README.md`, `docs-site/package.json`, `docs-site/package-lock.json`, `docsite/tools/assemble_pages.py`, `docs/index.md`, `docs/reference/developer-guide.md`, herald tests
**Spec:** `planning-artifacts/specs/spec-44-1-every-docs-page-renders-its-body-and-its-links-resolve.md`
**Given** the live site on 2026-10-14, where the markdown container of every shelf page holds 0 words and `pages-check` walks links on herald pages only
**When** the site builds
**Then** every shelf page's markdown container holds its file's text; every local link in a shelf body resolves inside the artifact under the base path (a `README.md` link to its directory index; a link to a repo file the shelf does not publish to that file's repository page); no shelf page loads an image from another origin
**And** `pages-check` exits 1 on an empty shelf body, a shelf link that does not resolve, and a shelf link missing the base path; the two vendored plugins match upstream's git blob ids and their README sha256 rows; `pages-check`, `docs-site-validate` and `pyforge-herald-test` exit 0
**Status:** done

## Epic 45: Herald's built-site tests install docs-site first, in preflight and CI (fix under spec-pyforge-herald CAP-61; no CAP)

Minted and fixed 2026-10-16 from the station Dream's Realization log entry of the same date (the built-site tests skip
silently), which steward Story 105.1 named as residual risk. A herald-only diff selects herald's suite in
`pr-preflight` but not `docs-site-install`, and CI's herald job never installs docs-site, so the 25 tests behind
`needs_astro` skipped on every fresh worktree and every runner, and CAP-61's "`pyforge-herald-test` is green" held
nothing about the built site. **HARD boundaries:**
- A fix: no CAP, no FR, no flag (`spec-feature-flag-governance` Q1), no `SPEC.md` change.
- A task-graph change: `pixi.lock` and `environment.yaml` do not change; no package joins an environment.
- `pyforge-herald-test`, `pyforge-station-tests` and the SBOM laptop gate stay free of the `site` environment and npm
  (fnd:CAP-13; the operator's ruling on the independent review, 2026-10-16).
- The coverage gate's task takes no install dependency (its lane can be selected without the install's).
- 105.1's docs-site set and meta test stay exact.

### Story 45.1: Herald's built-site tests install docs-site first, in preflight and CI

As the operator who reads a green herald CI job as proof that the Pages artifact builds,
I want CI and the preflight to install docs-site before herald's suite, and CI to fail when the install is missing,
So that the built-site tests run there instead of skipping without a word, while the laptop gate stays npm-free.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** fix under spec-pyforge-herald CAP-61 (its success: `pyforge-herald-test` is green), on herald:AD-23 and AD-21; holds `fnd:CAP-13`; works with `pyforge-steward:CAP-159` (Stories 71.2, 103.6, 105.1) and `pyforge-steward:CAP-167` (Story 100.4) • Dream 2026-10-16 (the built-site tests skip silently) • steward Story 105.1's residual risk • orchestrating session's brief and the independent review, 2026-10-16
**Flag:** none — a fix (`spec-feature-flag-governance` Q1); the spec carries `flag-exempt: detector-or-gate` as well, because the suite task is a gate
**Surface:** `pixi.toml` (new cmd-less `pyforge-herald-test-built`; `pyforge-herald-test-coverage`'s install dependency and variable; `pr-preflight-lanes`' install leg; comments); `.github/workflows/pyforge-station-tests.yml` (the herald job's setup-pixi `environments` and its strict step; steward's file); `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` (the touched cut keeps a selected install beside a kept docs-site lane; `--skip-deps` on the collect-only fallback) and `estate_verify.py` (a lane's dependencies run first); steward tests `tests/unit/test_preflight_scope.py`, `test_preflight_selection.py`, `test_preflight_suite_reduction.py`, `test_estate_verify.py`; herald `tests/meta/pages_astro.py`, `test_agent_surface_and_changes.py`, `test_built_site_tests_install_first.py` (new), `test_preflight_pages_lane.py` and three herald test docstrings; `docs/how-to/pixi-tasks.md` and `docs/map.yaml` (regenerated); steward's `deferred-work-ledger.md` (`DW-steward-103-6-1` extended, `DW-steward-45-1-1` added)
**Spec:** `planning-artifacts/specs/spec-45-1-the-built-site-tests-install-docs-site-first.md`
**Given** `d21af06fbc`, where a diff touching only herald's tests makes `run_preflight` select `pyforge-herald-test` and not `docs-site-install`, CI's herald job sets up only `pyforge-herald`, and on a tree with no `docs-site/node_modules` herald reports 2033 passed and 30 skipped, 25 skips naming the install
**When** CI's herald job runs, or the preflight runs a herald-only diff in the full or the touched scope
**Then** `docs-site-install` (`npm ci` in the `site` environment) runs before herald's suite: CI's step runs `pyforge-herald-test-built` (the install, then `pyforge-herald-test`), and the preflight selects the install from that step, declares it first among the docs-site lanes and keeps it in a touched run; the same fresh tree reports 2074 passed and 5 skipped (the 25 built-site tests run, plus this story's 16 tests)
**And** under CI's `HERALD_DOCS_SITE_REQUIRED=1` a missing install fails each built-site test, naming the install; `pyforge-herald-test`, `pyforge-station-tests` and `sbom-laptop-gate` name no task in `site` (dry-run); `estate verify --lane` runs a lane's dependencies first; the coverage gate's task has no install dependency; 105.1's set and meta test are unchanged; the herald CI task, steward's suite, `lint-types` and `detectors-ci` exit 0
**Status:** done

## Epic 46: The herald PRD's FR arrows name the capabilities the Spec carries

Minted 2026-10-25 from the station Dream's entry of the same date (the PRD's FR arrows were mapped by section, not
traced), at the operator's rulings "Do rows 1-5 in one PR" and "CAP-11..13 (Recommended)" for the contested rows. The
2026-09-17 one-chain fold gave every FR in a feature group the arrow of one capability, and three groups (the Moments
CLI, the web surface, evidence linking) name the wrong one. A chore under `spec-one-chain-per-station` CAP-5 and CAP-3:
no CAP is minted and no flag is added. It is a new epic because the concern is the PRD's traceability, not any
capability epic.
**HARD boundaries:**
- Only the eleven approved arrows change; no FR title, body or number moves.
- No `SPEC.md` change and no detector rule change.

### Story 46.1: Every herald PRD FR arrow names the Spec capability that realizes it

As the operator reading the herald PRD to learn which capability a requirement serves,
I want every `FR-n ← CAP-m` arrow to name the capability the Spec actually carries,
So that a requirement traces to its contract instead of to the section the fold mapped it from.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (FRs derive from CAPs) and CAP-3 (the station fold procedure) • Dream 2026-10-25 (the PRD's FR arrows were mapped by section, not traced) • operator rulings 2026-10-25
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `planning-artifacts/prds/prd-pyforge-herald-2026-08-01/prd.md` (eleven FR arrows and a currency-reconciliation section); the spine and epics `updated:` re-stamps
**Spec:** `planning-artifacts/specs/spec-46-1-every-herald-prd-fr-arrow-names-the-spec-capability-that-realizes-it.md`
**Given** `fd06415e4d`, where the fold commit `4251c42229` gave FR-1.1..FR-1.3 CAP-1, FR-2.1..FR-2.3 CAP-3 and FR-6.1..FR-6.3 CAP-11 by section
**When** the story lands
**Then** each of the eleven lines carries the arrow in the spec-pyforge-herald memlog's 2026-10-25 table as amended after review, and every cited CAP exists
**And** doctor's `fr-without-cap` and the planning detectors stay green
**Status:** done

## Epic 47: The herald Spec's capability text is whole again (spec-one-chain-per-station CAP-5 amended, CAP-3)

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit. Story 46.1 made every herald arrow point at the right capability; this epic makes the capabilities readable: the 2026-09-17 fold left 20 titles as `from spec-<old>`, 12 bullets as 'See absorbed Spec memlog' and 8 cut mid-sentence. Story 47.1 restores them by script from the pre-fold text, with the 15 authored lines recorded in the memlog for review. A chore epic under `spec-one-chain-per-station` CAP-5 as amended; no CAP, no flag, no PRD requirement changes.
**HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog decision, then the script render, both self-validate passes logged; 61 capability lines before and after.
- No CAP id, order, provenance or status moves; no PRD requirement changes.

### Story 47.1: The herald Spec's fold-cut capability text is restored

As a reader who opens a herald capability to learn what it guarantees,
I want every capability block in `spec-pyforge-herald/SPEC.md` to carry a real title and the full intent and success the 2026-09-17 fold cut or replaced with a placeholder,
So that a PRD arrow's target says what it realizes, and the detector's title-overlap guard reads real titles.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (amended 2026-10-26) and CAP-3 (the station fold procedure); spec-pyforge-herald CAP-1..CAP-47 (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/SPEC.md` (20 placeholder titles `from spec-…` replaced — 9 restored from the pre-fold source line, 11 authored from the capability's intent; 8 intent/success bullets reading 'See absorbed Spec memlog' restored from the source, 3 intents and 1 success authored where the source carried none; 8 cut bullets rejoined — by script from `git show 4251c42229^`, every id, order and provenance line stable); `.memlog.md` (the correction and decision entries carrying the authored text); PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-47-1-the-herald-spec-s-fold-cut-capability-text-is-restored.md`
**Given** at `92fa3edbbd` 20 herald CAP titles read `from spec-<old>` (the source line was a title-less `**CAP-k**`), 12 bullets read 'See absorbed Spec memlog and git history.' and 8 bullets end mid-sentence (fold `4251c42229`)
**When** the restore script rejoins each cut bullet to its pre-fold source text, restores each placeholder from the source block or the source memlog's capability entry, and takes the authored titles and bullets the memlog decision of 2026-10-26 carries where the source has none
**Then** no capability line reads `from spec-`, no bullet reads 'See absorbed', every intent and success is the source's full text or the recorded authored text, and the independent review reads every authored title and bullet
**And** 61 capability lines before and after; no id, order, provenance line or status moves; `chain-completeness`, `chain-currency` (herald) and `detectors-ci` stay green
**Status:** done

## Epic 48: The archived herald Dreams live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-26 from `docs/governance/spec-one-chain-per-station/SPEC.md`, capability spec-one-chain-per-station:CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: a Dream is live in
`docs/dreams/` or archived under `archive/docs/dreams/`, never both, and a folded satellite leaves the live tree only
once its whole body sits verbatim in a dated section of its station Dream (CHAIN-STANDARD §11; doctor's
`fold-complete` check, Story 36.1, proves it). On 2026-10-26, at `97c8211773`, 10 herald Dreams under `docs/dreams/`
still read `status: archived` — the satellites the 2026-09-16/17 fold absorbed and left in place behind a
`Consolidated into` banner. Herald mints no CAP and registers no FR for this story: the CAP is the Guild Spec's,
enumerated here and in that Spec's `.memlog.md`, as the relay epics of 2026-09-29 do (doctor Epic 36, marshal Epic 75,
herald Epic 33). One of the eight station stories of the 2026-10-26 one-PR move (the #2240 / #2319 / #2322 shape).
**HARD boundaries:** every move is a `git mv`; a body is pasted verbatim with its headings demoted one level, never
trimmed; a moved file keeps its frontmatter and loses only the one-chain fold banner; dated records (memlogs, story
specs, epic bodies, PRD prose, ledgers, research) keep the path they were written with; `SPEC.md` is never
hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes logged). The story is a
`chore`.

### Story 48.1: Herald's ten archived Dreams leave the live tree, and deck-facts reads a deck's Dream under the archive

As a reader of `docs/dreams/`,
I want herald's 10 archived satellite Dreams to live under `archive/docs/dreams/<same name>`, each with its whole body verbatim in `docs/dreams/pyforge-herald.md`,
So that the live tree holds live Dreams only and nothing a satellite said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11: one archive home; a fold is complete before the file moves; readers follow the move); no herald CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/dreams/pyforge-herald.md` (10 dated 2026-10-26 sections, one per satellite whose long paragraphs were not all there: the body verbatim, headings demoted one level, the fold banner left out); `archive/docs/dreams/<slug>.md` × 10 (each moved with `git mv`, its banner stripped, its frontmatter unchanged); `docs/dreams/README.md` (the 10 interim rows leave with their files); `specs/spec-pyforge-herald/SPEC.md` (`surface:` and `covers-dreams:` entries name the archive paths) and the 10 absorbed pointer Specs whose `owner-dream:` named a moved file; `.memlog.md` (the surface reconcile); `scripts/deck_facts.py` (a deck's own Dream is read under `archive/docs/dreams/` when `docs/dreams/` lacks it, the live copy winning — the per-deck half of what Story 33.1 did for the genesis counts), `tests/scripts/test_deck_facts.py` (three tests), `presentations/presenton-pixi-image/facts.yaml`, `presentations/unity-data-stack/facts.yaml`, `presentations/wasm-analytics-stack/facts.yaml` (`source:` names the archive path), and the herald package's docstrings, comments and docs that cited `herald-moments-2-4-live-backend` and `design-sync-loop` by path (`cli.py`, `claims.py`, `notices.py`, `progress.py`, `registry.py`, `deck_pipeline.py`, `web/src/panels/ProgressPanel.jsx`, `docs/README.md`, `docs/operator-guide.md`, `docs/cli-runbooks.md`, the three `tests/unit/test_*_epic11.py` docstrings)
**Spec:** `planning-artifacts/specs/spec-48-1-herald-s-ten-archived-dreams-leave-the-live-tree-and-deck-facts-reads-a-deck-s-dream-under-the-archive.md`
**Given** at `97c8211773` 10 herald Dreams under `docs/dreams/` read `status: archived`, every one with paragraphs nowhere but in the archived file — measured with `fold-complete`'s own `long_paragraphs`
**When** each incomplete body is pasted verbatim into a dated section of `docs/dreams/pyforge-herald.md` and every one of the 10 moves to `archive/docs/dreams/`
**Then** `fold-complete` reads each of the 10 as a complete fold and no herald Dream in `docs/dreams/` reads `status: archived`; every live pointer that named a moved file names its archive path
**And** `dreams-hygiene`, `dream-chain`, `chain-sprawl` (its baseline pruned), `governance-currency`, `spec-surface`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done

## Epic 49: The absorbed herald Spec folders live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-27 from `docs/governance/spec-one-chain-per-station/SPEC.md` (spec-one-chain-per-station:CAP-11; owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: everything the fleet retires
leaves the live tree for `archive/<original path>`, and after the archived Dreams (PR #2328) come the absorbed and archived
Spec folders, each with its memlog and its companions (CHAIN-STANDARD §11 step 2). On 2026-10-27, at `9dd0a8f1f9`, 9
`status: absorbed` Spec folders still sat under `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/`.
Herald mints no CAP and registers no FR for this story: the CAP is the Guild Spec's, enumerated here and in that
Spec's `.memlog.md`, the relay shape of doctor Epic 36, marshal Epic 75, herald Epic 33 and the 2026-10-26 mop. One of the
eight station stories of the 2026-10-27 one-PR close-out of spec-one-chain-per-station:CAP-11. **HARD boundaries:** every move is a `git mv`; nothing
is deleted; a moved file's text is unchanged except the memlog event appended before the move; a live companion is carried
into the station Spec folder, never archived (operator ruling 2026-10-27); dated records keep the path they were written
with; `SPEC.md` is never hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes
logged). The story is a `chore`.

### Story 49.1: Herald's absorbed Spec folders move to the archive home

As a reader of the herald planning tree,
I want the station's 9 absorbed Spec folders to live under `archive/<original path>`, each with its pointer, memlog and record companions,
So that `specs/` holds the station Spec, its declared seams and its story specs only, and nothing an absorbed Spec said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11 step 2: the absorbed and archived Spec folders move, each with its memlog and every companion; readers follow the move); no herald CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `archive/_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-<slug>/` × 9 (each moved with `git mv`: its pointer `SPEC.md`, its `.memlog.md` and its record companions); the 2 live companions `spec-deck-family-currency/facts-ledger.md`, `spec-deck-family-currency/infographic-standard.md` carried with `git mv` into `specs/spec-pyforge-herald/` before their folders move (operator ruling 2026-10-27), their readers following; every live pointer that named a moved path (code, tests, workflows, docs, `docs/foundry/capability-ledger.yaml`'s source paths); `docs/governance/chain-sprawl-baseline.json` (the moved folders' entries leave); `specs/spec-pyforge-herald/.memlog.md` (the surface reconcile)
**Spec:** `planning-artifacts/specs/spec-49-1-herald-s-absorbed-spec-folders-move-to-the-archive-home.md`
**Given** at `9dd0a8f1f9` 9 `status: absorbed` Spec folders sat under the station `specs/` directory
**When** each live companion is carried into `specs/spec-pyforge-herald/` and every absorbed folder moves to `archive/<original path>`
**Then** no folder under `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/` reads `status: absorbed`, each moved folder keeps its files, and every live pointer names the file's new path
**And** `chain-sprawl` (its baseline pruned), `dream-chain`, `governance-currency`, `spec-surface`, `ad-citation`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green, and the station suite passes
**Status:** done

## Epic 50: The herald Spec says what is true (cutover readiness; spec-pyforge-herald CAP-62)

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log, the three 2026-11-10 entries: "Accept all",
"Retire both", then "Accept all, run mint"). The fleet audit at `82a2b18828`
(`research/cutover-readiness-audit-2026-11-10.md`) found 42 of the Spec's 61 capability markers stale against a ledger
of 152/152 stories done, seven capability bodies still describing the retired docsite, no Constraints, Non-goals or
Assumptions section, and no CLI flag, MCP tool, flag key, environment variable or exit code named anywhere in the
Spec. Story 50.1 makes every marker and body say what is true. Story 50.3 writes herald's public contract as one
companion that a meta-test holds the code to (CAP-62, FR-14.1). Story 50.4 re-keys herald's source citations to the
folded Spec's ids. Story 50.2 closes the chain once the code stories are done. One of the eight station chains of the
2026-11-10 single-PR cutover readiness change (branch `cutover-readiness-2026-11-10`).
**HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog entry first, then the anchored script render, both self-validate passes
  logged (operator approval of 2026-11-10 for this PR). At build only Story 50.1 and then Story 50.2 write the Spec.
- A capability marker reads `(ready <date>)`, `(shipped <date>)` or `(retired <date>[: <reason>])`, with a qualifier
  after a semicolon: `not met: <clause>, DW-<id>`, `operator act open, DW-<id>`, `superseded by CAP-n` (ruling 2 of
  the second addendum; CHAIN-STANDARD § 4 as steward Story 120.3 amends it). There is no `(unbuilt)` marker.
- No new behaviour and no new kill switch: an unmet clause is stated and tracked by a deferred-work row (ruling 5).
- No CAP id, order or provenance arrow moves; CAP-62 is the one capability minted.

### Story 50.1: Every herald capability's marker and text say what is true

As a reader who rebuilds herald from its Spec,
I want every capability marker and body to say what the code and the ledger show today,
So that a shipped capability reads shipped, a retired one says what stands in its place, and an unmet clause names the row that tracks it.

**Type:** chore • **Effort:** L • **Deps:** — • **FR/AD:** no FR or AD moves; the text and markers of spec-pyforge-herald CAP-1, CAP-4, CAP-6, CAP-8, CAP-10, CAP-11, CAP-15, CAP-16 and CAP-20..CAP-61 (the fifteen memlog decisions marked "Story 50.1 renders": fourteen of 2026-11-10 and the mint review's one of 2026-11-11, which gives CAP-44, CAP-52, CAP-53, CAP-56 and CAP-61 their shipped markers); CHAIN-STANDARD § 3 step 7 and § 4 • Dream 2026-11-10 (cutover readiness) • operator rulings 2026-11-10 (second addendum, rulings 2 and 4: CAP-6 retires, CAP-11's cost-derivation clause is struck, CAP-38 and CAP-39 take the operator-run form)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/SPEC.md` (one anchored script render of the memlog's fifteen "Story 50.1 renders" decisions; the CAP-46 and CAP-62 blocks stay as the mint wrote them); `.memlog.md` (one `change` entry carrying the shipped-date table, then the two self-validate events); `planning-artifacts/deferred-work-ledger.md` (`DW-herald-50-1-3` added; one dated sentence appended to `DW-herald-egm-2026-11-01-1` and one to `DW-21-7-1`, which stays open); its own story spec (`DW-herald-50-1-3` in its `deferred:` frontmatter)
**Spec:** `planning-artifacts/specs/spec-50-1-every-herald-capability-s-marker-and-text-say-what-is-true.md`
**Given** at `82a2b18828` 19 markers read shipped, 37 ready and 5 in-progress against a ledger of 152/152 stories done, and CAP-44, CAP-45, CAP-46, CAP-49, CAP-52, CAP-53 and CAP-56 describe the retired docsite as live
**When** the story renders the memlog's fifteen "Story 50.1 renders" decisions in one re-derive, each shipped date read from the landing of the last story before Epic 50 whose FR/AD line cites the capability
**Then** 62 capability lines each open with one dated `ready`, `shipped` or `retired` marker; none reads `in-progress`; `ready` survives on CAP-46 and CAP-62 only; CAP-6 reads retired, CAP-45 and CAP-49 read retired and carried by CAP-61; CAP-44, CAP-52, CAP-53, CAP-56 and CAP-61 read shipped; CAP-36, CAP-50 and CAP-61 name their unmet clause and its row; CAP-47 and CAP-59 name the open operator act; CAP-38 and CAP-39 read the operator-run form and CAP-11 the hand-entered cost
**And** no retired artifact is a present-tense condition in CAP-44, CAP-45, CAP-46, CAP-49, CAP-52, CAP-53 or CAP-56; every deferred-work id a marker cites has a tracked row; `chain-completeness`, `status-body-consistency` and `deferred-work-check` exit 0
**Status:** done

### Story 50.2: The herald Spec has its Constraints, Non-goals and Assumptions again, and the chain closes on what landed

As a reader of herald's Spec and its chain,
I want the Spec's Constraints, Non-goals and Assumptions back, its Why measured, its companions dated, CAP-46 and CAP-62 marked shipped, and the PRD, spine, brief, epics and Dream re-stamped,
So that the Spec is a whole five-field contract and herald's chain reads current on the day the change lands.

**Type:** chore • **Effort:** M • **Deps:** S-50.1, S-50.3, S-50.4, S-51.1, S-51.2, S-52.1, S-52.2 • **FR/AD:** no FR or AD moves; spec-pyforge-herald CAP-46 and CAP-62 flip to shipped; the Spec's Constraints, Non-goals and Assumptions re-derived from the memlog; CHAIN-STANDARD § 3 step 7 • Dream 2026-11-10 (cutover readiness)
**Cross-station gate:** steward Story 121.7 (the capability ledger regenerated after every Spec sweep), held by the single PR's integration order, not by a ledger `blocked` row
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/SPEC.md` and `.memlog.md` (the three sections, `surface:` gains `scripts/deck_export.py`, `companions:` gains `contract.md`, the Why measured and dated, CAP-46 and CAP-62 shipped, one `Surface reconcile` event per story naming each governed path it moved); the six 2026-08-02 companions (one `> **Standing:**` line each) and `facts-ledger.md` (line 50, and a note on line 40); the PRD, the spine, the brief and `epics.md` (re-stamps); `planning-artifacts/deferred-work-ledger.md` (the rows the other stories' Planned deferral sections name, `DW-herald-50-2-1`, `DW-herald-cutover-2026-11-10-1` and `-2`); the `deferred:` frontmatter of its own story spec and of the spec-50-3, spec-50-4 (only if Story 50.4 listed an unplaced citation), spec-52-1 and spec-52-2 story specs; `docs/dreams/pyforge-herald.md` (the landed line); a new `retros/retro-pyforge-herald-2026-11-*.md` and `implementation-readiness-report-2026-11-*.md`
**Spec:** `planning-artifacts/specs/spec-50-2-the-herald-spec-has-its-constraints-non-goals-and-assumptions-again-and-the-chain-closes-on-what-landed.md`
**Given** the seven other stories of Epics 50, 51 and 52 are done on the integration branch, and the Spec's headings are Why, Capabilities, Fold provenance and Open Questions only
**When** the story re-derives the Spec once from the memlog (constraints, non-goals and assumptions, the new assumptions, the frontmatter, the Why, the two marker flips, the reconcile events) and then re-stamps the chain
**Then** `## Constraints`, `## Non-goals` and `## Assumptions` exist, each rendering every live memlog entry of its type; no capability reads `ready`; CAP-46 names only check keys `verify_claims.py` has; every governed path the change moved has a reconcile line naming its full path
**And** the PRD's FR-14.1 and FR-12.5 arrows stand, the Dream carries the landed line, the retro and the readiness report exist, and `chain-completeness`, `dream-chain`, `dreams-hygiene`, `status-body-consistency`, `ad-citation`, `deferred-work-check`, `fr-without-cap-check` and `chain-currency-sweep-check -- --project pyforge-herald` exit 0
**Status:** done

### Story 50.3: Herald's public contract is one companion, and a meta-test holds the code to it

As a second root rebuilding herald from its Spec,
I want every CLI verb and flag, MCP tool, flag key, environment variable, error class and exit code herald exposes listed in one companion that a test keeps equal to the code,
So that the surface a caller touches is part of the contract, and a drift in either direction fails herald's own suite.

**Type:** feature • **Effort:** L • **Deps:** S-52.1 • **FR/AD:** FR-14.1 ← CAP-62 (spec-pyforge-herald, minted 2026-11-10); no AD added (the spine records why); the MCP face's row names spec-pyforge-unifying-strategy:CAP-20 (steward Epic 119); `cli.py`'s 22 capability citations re-keyed under CHAIN-STANDARD § 6 • Dream 2026-11-10 (cutover readiness)
**Flag:** `flag-exempt: detector-or-gate` (a companion and the test that judges it; a gated gate reports a silent green); the `cli.py` edit is citation and help text, no behaviour
**Surface:** `planning-artifacts/specs/spec-pyforge-herald/contract.md` (new, written by hand from the code: one table per kind, a CAP column on the verb table); `src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py` (new, `pytestmark = pytest.mark.live_tree`); `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py` (its 22 capability citations re-keyed to the folded Spec's ids; the deck group's help lists its verbs from the parser; nothing else in the module changes)
**Spec:** `planning-artifacts/specs/spec-50-3-herald-s-public-contract-is-one-companion-and-a-meta-test-holds-the-code-to-it.md`
**Given** on 2026-11-10 herald exposes 5 top-level commands, 12 deck verbs, 30 `add_parser` and 82 `add_argument` calls, two MCP tools (`start_notice`, `get_notice`), five `*_FLAG` constants, three documented keys in `docs-site/src/lib/flags.ts` and exit codes 0 to 4, and the Spec names none of them
**When** `contract.md` lists them and `test_public_contract.py` compares it with the parser, `mcp_asgi.py`, the flag constants, the flag readers of `flags.ts` (an exported function whose doc comment opens with a backticked `pyforge\.[a-z_]+\.[a-z_]+` key; the generic helper `envFlagOn` exempt by name), the environment reads in every form the tree uses (in the package: a literal read through `os.environ.get`, `os.environ[…]` or `os.getenv`, and every `*_ENV` or `*_ENV_VAR` string constant however it is read; under docs-site: `process.env.X`, `process.env[CONST]` resolved through its constant, `env.X` on an injected env record, and the string argument of `envFlagOn(…)`; `import.meta.env` is not scanned) and `pyforge.herald.errors`
**Then** the test exits 0 on the tree, and its planted cases (at least 10) fail naming an extra verb, option, MCP tool, `*_FLAG` constant, exported `flags.ts` function other than `envFlagOn` with no documented key, environment variable read as `process.env.X`, environment variable read as `env.X`, or error class, a contract row the code lacks, and a source that imports `pyforge.core.cutover_root` against a contract with no `roots.this` row
**And** every capability citation in `cli.py` names a capability its verb's contract row names, no pre-fold number pair remains, and `pyforge-herald-test`, `lint-types` and `pyforge-herald-coverage-gate` exit 0
**Status:** done

### Story 50.4: Herald's source comments and docstrings cite the folded Spec's capability ids

As a reader of herald's source who looks up the capability a module serves,
I want every comment and docstring citation under `src/shared/packages/pyforge-herald/src` to name the folded Spec's capability id,
So that a module's `CAP-n` points at the capability it realizes, not at an id from before the 2026-09-17 remint.

**Type:** chore • **Effort:** S • **Deps:** S-50.1, S-50.3, S-52.2 • **FR/AD:** no FR or AD; CHAIN-STANDARD § 6 (code-cited ids migrate); the 2026-09-17 remint table in spec-pyforge-herald's memlog is the map; sibling of steward Story 122.4 • Dream 2026-11-10 (cutover readiness)
**Flag:** none (`type: chore`; comment and docstring lines only)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/**/*.py` (comment and docstring lines only; not `cli.py`, which is Story 50.3's, and not `local_ship.py`'s code lines, which are Story 52.2's); its own story spec (a Planned deferral section only, if a citation cannot be placed; Story 50.2 writes its row)
**Spec:** `planning-artifacts/specs/spec-50-4-herald-s-source-comments-and-docstrings-cite-the-folded-spec-s-capability-ids.md`
**Given** at `82a2b18828` 70 citations on 67 lines (the sites, listed by module and line in the story spec) in 11 modules under herald's `src` name capability ids from before the 2026-09-17 remint (the audit's 93, less `cli.py`'s 23)
**When** each is re-keyed to the spec-pyforge-herald id that absorbed it
**Then** each site's line text at `82a2b18828` is gone from its module, unless the story spec's Planned deferral section names it as `<module>:<line>` with its reason (at least `registry.py:437`, an f-string the push-and-prove ledger writes; `registry.py:447`, the docstring quoting it; and `transport/base.py:117` and `transport/mcp_transport.py:129`, attribute docstrings of `MODERNIST_DESIGN_SYSTEM_ID` and `_FETCH_TIMEOUT_SECONDS`: string statements that are not the first statement of a body, which the fingerprint keeps as code, so re-keying them changes the AST); the check exits 1 on today's tree and on any hollow landing; every edited module has the same syntax tree once docstrings are dropped, so `scripts/coverage_gate.py`'s `ast_fingerprint` reads it as untouched; and every added line carries a citation, judged in Python from a diff file, with no pipe, and an empty diff fails
**And** herald's package half (`-m 'not slow and not live_tree'`) and `lint-types` exit 0
**Status:** done

## Epic 51: The dossier's figures are counted and its cutover claims are bound to the ledgers (spec-pyforge-herald CAP-46; spec-python-foundry-cutover:CAP-14)

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10. The dossier is the cutover state `AGENTS.md` points every reader to. On 2026-11-10, 31 of its 42 stats and
its scale table are typed, its A→B section predates the rulings and says 44.4 to 44.6 are parked at backlog, its herald
section lists 8 of 12 deck verbs and says there is no MCP server code, and nothing checks an A→B row against the steward
ledger. Story 51.1 makes every band figure and scale-table row a count taken at build, and the build refuses a typed
stat (CAP-46 amended, FR-12.5 amended). Story 51.2 rewrites the cutover claims, the herald section and the stale prose
from the tree and the rulings, and binds each A→B row to assertions a test resolves (spec-python-foundry-cutover:CAP-14,
herald Epic 26: the dossier states the cutover's control plane). **HARD boundaries:**
- No figure is typed back in to replace a removed tile; a fact nothing can count stays in its section's prose under
  that section's `measured:` date (operator, 2026-11-10: the 28 uncountable tiles leave the bands).
- The measurer gains closed, structural counts only, as static reads under `--root`; no free-form pattern key, no git
  call; bespoke Python under `docs-site/` stays under 300 lines (herald:AD-23).
- The flip trigger is stated as ruled: the operator flips `pyforge.cutover_root` by hand, with no loop running, once
  the Launch slice is proven; nothing flips it automatically (second addendum, ruling 1).
- Herald imports no `pyforge.steward` and calls no `gh`; every assertion is resolved as data from tracked files.

### Story 51.1: No dossier figure is typed: every stats band and the scale table are counted at build

As a reader of the dossier,
I want every figure in a stats band and every row of the scale table counted from the tree at build,
So that no stale typed figure reaches the page, and a typed stat fails the build instead of shipping.

**Type:** fix • **Effort:** L • **Deps:** S-52.1 • **FR/AD:** FR-12.5 ← CAP-61, CAP-46 (amended 2026-11-10); spec-pyforge-herald CAP-46 (amended 2026-11-10 by the mint: dossier figures are counted from the tree at build); herald:AD-23 (one generator; bespoke Python under `docs-site/` under 300 lines) • Dream 2026-11-10 (cutover readiness)
**Flag:** `flag-exempt: detector-or-gate` (`type: fix`; the measurer and the schema refusal are the build's gate on what the dossier may show, and a flag-off path would be the typed-figure path this story ends)
**Surface:** `docs-site/scripts/verify_claims.py` (closed keys `stories_epics`, `fleet_test_lines`, `fleet_stories_epics`, `stations`, and a checked table block's rows by `section:`); `docs-site/src/loaders/dossier-loader.ts` (applies the measured table rows); `docs-site/src/content.config.ts` (refuses a stat with no `check:`); `docs-site/src/content/dossier/dossier.yml` (the hero `stats:`, each section's `stats` block and the § 09.6 table's `check:` / `section:` keys and counted cells only); `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py` (fixture ledgers and `pyforge-core`); `tests/unit/test_verify_claims_emit.py`; `tests/meta/test_one_generator.py`
**Spec:** `planning-artifacts/specs/spec-51-1-no-dossier-figure-is-typed-every-stats-band-and-the-scale-table-are-counted-at-build.md`
**Given** on 2026-11-10 only 11 of the dossier's 42 stats carry `check:` and the § 09.6 scale table is typed, so '47 / 12', '15 duties' and 4,049 lines for core reach the page
**When** the measurer counts the four section keys and four hero keys and the checked scale table, `dossier-loader.ts` applies the rows, `content.config.ts` refuses a stat with no `check:`, and `dossier.yml` carries four counted tiles per band and four in the hero
**Then** `verify_claims.py --emit` on the live tree emits every new key, eight station sections and nine scale-table rows; every hero and band stat carries `check:` and the one scale table is checked with a `section:` on every row; the stale typed tiles are gone
**And** the fixture tests cover each key and each refusal, a fixture dossier with one unchecked stat fails the build naming its section and label, bespoke Python under `docs-site/` stays under 300 lines, and `pages-check`, `pyforge-herald-test-built` and `lint-types` exit 0
**Status:** done

### Story 51.2: The dossier's cutover claims, herald section and stale prose are true today, and a test resolves each claim

As the operator who reads the dossier's A→B section as the cutover's state,
I want every A→B row, the herald section and the stale prose rewritten from the tree and the 2026-11-10 rulings, each A→B claim carrying assertions a test resolves,
So that the page says what is true today and turns red the day a row it states stops holding.

**Type:** docs • **Effort:** L • **Deps:** S-51.1, S-52.1 • **FR/AD:** no FR or AD moves; spec-python-foundry-cutover:CAP-14 (the dossier states the cutover's control plane; herald Epic 26); spec-pyforge-herald CAP-43 and CAP-61 (the dossier as the one source, one generator) • Dream 2026-11-10 (cutover readiness) • operator rulings 2026-11-10 (rulings 1 to 4 and the second addendum)
**Cross-station gates:** doctor Story 56.5 (`docs/map.yaml` is written after its stamp edit) and steward Story 124.1 (the suites' two task halves), held by the single PR's integration order, not by ledger `blocked` rows; build after control-plane's ledger and Epic 44 edits are on the branch
**Flag:** `flag-exempt: detector-or-gate` (`type: docs`, as Story 26.1; the test judges the content; the agent-surface edit removes machine keys from published text and adds none)
**Surface:** `docs-site/src/content/dossier/dossier.yml` (everything Story 51.1 did not touch: the A→B rows and their `asserts:`, the header comment, `eyebrow`, `summary`, the `estate` and `verified` sections, the `herald` section, the four steward duty statements, § 09.3, the § 09.6 Shape column, § 09.7, `footer`); `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py` (new, `live_tree`); `docs-site/src/lib/agent-surface.ts` (`asserts`, `check`, `source` and `section` join `NON_TEXT_KEYS`); `tests/meta/test_agent_surface_and_changes.py`; `docs/map.yaml` and `docs/MAP.md` (only where another unit asked for a row)
**Spec:** `planning-artifacts/specs/spec-51-2-the-dossier-s-cutover-claims-herald-section-and-stale-prose-are-true-today-and-a-test-resolves-each-claim.md`
**Given** on 2026-11-10 the dossier says 44.4 to 44.6 are parked at backlog (they are `blocked`), dates its control plane 2026-10-14, says B is rebuilt from Frame + Spec, lists 8 of 12 deck verbs, says herald has no MCP server code, counts steward's duties as 15, names the dead path `site/tools/verify_claims.py`, and no test reads an A→B row against a ledger
**When** the story rewrites those lines from the tree and the rulings and gives every A→B.3 row, Operator watch line and § 10 row an `asserts:` list from the closed grammar (`story:`, `epic:`, `flag:`, `ledger:mode:`, `ledger:claim:`, `ledger:claim-field=`)
**Then** `test_dossier_cutover_claims.py` resolves every assert against the tracked ledgers, the flag tree and the capability ledger, and its planted cases fail on a false, unasserted or unresolvable claim; the herald section's chips equal the deck parser's verbs and its text names `start_notice` and `get_notice`; the `pyforge.cutover_root` row states the ruled flip trigger
**And** none of the pre-ruling phrases or stale claims remains, no line says B is rebuilt from Frame and Spec, the published `/llms-full.txt` carries no machine key, `test_dossier_structure.py` passes unedited, and `pages-check`, `pyforge-herald-test-built`, `docs-map-hygiene-check` and `docs-currency-check` exit 0
**Status:** done

## Epic 52: Herald's suite and package stand as an oracle a second root can run (relay of spec-pyforge-steward:CAP-175; no herald CAP)

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10. Herald's tests bind to A's tree with no way to run the half that does not, its landing record types A's
forge slug, and its package `pixi.toml` states a Python floor of 3.12 against a 3.14 `pyproject.toml`. Story 52.1
marks herald's live-tree readers with `live_tree`, the convention steward Story 117.4 set
(`spec-pyforge-steward:CAP-175`, relayed; no herald CAP or FR, as doctor Story 55.4). Story 52.2 makes the landing record
name this checkout's forge through core's slug table and sets one Python floor (a fix under spec-pyforge-herald
CAP-38). **HARD boundaries:**
- Markers and one marker registration in Story 52.1; no test logic changes except the one named, only on request.
- Herald reads this checkout's identity (`roots.this` in `docs/governance/guild-roster.json`) through
  `pyforge.core.cutover_root.forge_slug_for`, never `root_of_record()`: only ruling 2's three consumers follow the root
  of record (second addendum, ruling 5). A roster without `roots.this` is a named refusal before any POST, never a
  fallback to A's slug.
- No new behaviour beyond that refusal and no new kill switch (ruling 5); `pixi.lock` is re-locked once for every
  station by steward-station, not here.

### Story 52.1: Herald's live-tree readers carry the live_tree marker

As a second root that runs herald's suite with only herald, core and the testing kit in its tree,
I want every herald test module that reads A's live tree marked `live_tree`,
So that the package half runs without A's tree and the live half is selected on its own.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** no herald CAP or FR; relay of spec-pyforge-steward:CAP-175 (operator ruling D4 of 2026-10-27; the `live_tree` convention of steward Story 117.4), as doctor Story 55.4 • Dream 2026-11-10 (cutover readiness)
**Flag:** `flag-exempt: detector-or-gate` (test markers and a marker registration, as doctor Story 55.4 and steward Story 117.4)
**Surface:** `src/shared/packages/pyforge-herald/pyproject.toml` (`[tool.pytest.ini_options] markers` gains `live_tree`); 39 test modules under `src/shared/packages/pyforge-herald/tests/` (`pytestmark = pytest.mark.live_tree`; the five that already assign `pytestmark` become a list): the 34 that steward's static scanner names and five it misses (the story spec lists every path); never `tests/unit/test_local_ship.py`, which stays a package-half module
**Spec:** `planning-artifacts/specs/spec-52-1-herald-s-live-tree-readers-carry-the-live-tree-marker.md`
**Given** on 2026-11-10 steward's scanner names 34 herald test modules that read outside the package and none carries `live_tree`, and herald registers no such marker
**When** each reader is marked and the marker is registered
**Then** the scanner finds no unmarked reader, the live and package halves together collect exactly what the task collected, and the unmarked modules pass on a tree that holds only `pyforge-herald`, `pyforge-core` and `pyforge-testing-kit`
**And** `pyforge-herald-test` and `lint-types` exit 0
**Status:** done

### Story 52.2: Herald's landing record names this checkout's forge, and its package names Python 3.14

As the operator whose landing records herald posts with `herald-ship-local`,
I want the record to name this checkout's forge, read from the roster through core's slug table, and the package to state one Python floor,
So that a second root's landings name its own forge, and the package's floor agrees with the interpreter.

**Type:** fix • **Effort:** S • **Deps:** S-50.3 • **FR/AD:** no FR or AD moves; a fix under spec-pyforge-herald CAP-38 (the landing record `herald-ship-local` posts); reads `roots.this` through `pyforge.core.cutover_root.forge_slug_for` • Dream 2026-11-10 (cutover readiness) • operator rulings 2026-11-10 (second addendum, ruling 5)
**Cross-station gates:** marshal Story 117.2 (core's forge slug table) and steward Story 121.4 (`roots.this` in `docs/governance/guild-roster.json`), held by the single PR's integration order, not by ledger `blocked` rows
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1: flagging a fix keeps the bug reachable; it reads no flag key)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/local_ship.py` (`_DEFAULT_REPO` goes; `build_on_pr_close_body(landing, *, repo=None)` resolves the slug at call time); `tests/unit/test_local_ship.py`; `src/shared/packages/pyforge-herald/pixi.toml` (`python = ">=3.14"` twice); `src/shared/packages/pyforge-herald/README.md` (the status line counts nothing by hand); `planning-artifacts/specs/spec-pyforge-herald/contract.md` (one row: the roster key herald reads)
**Spec:** `planning-artifacts/specs/spec-52-2-herald-s-landing-record-names-this-checkout-s-forge-and-its-package-names-python-3-14.md`
**Given** `local_ship.py:31` types `rxm7706/local-recipes`, the package `pixi.toml` states `python >=3.12` twice against a 3.14 `pyproject.toml`, and the README says 47 stories
**When** the slug is read from `roots.this` through `forge_slug_for` (an explicit `repo=` wins and reads no roster), the floor is set to 3.14 and the README points at the ledger
**Then** a roster whose `roots.this` is `local-recipes` gives A's slug, `foundry` gives core's foundry slug, and a roster without `roots.this` (or none above the working directory) makes `local_ship.main` print a named error and return 1 before any POST
**And** no forge slug or `root_of_record` is typed in herald's source, `test_local_ship.py` passes on a tree with no roster and no flag tree, `contract.md` names `roots.this`, and `pyforge-herald-test`, `pyforge-herald-coverage-gate` and `target-version-check` exit 0, each run as `pixi run --frozen`, and `pixi.lock` is unchanged from the story's baseline (steward-station re-locks once after the wave)
**Status:** done

## Epic 53: The Pages site reads as one product (spec-pyforge-herald CAP-63)

Minted 2026-11-22 from the station Dream's entry of the same date and the operator's rulings of 2026-11-22 on the UX review of
the live site: all three audiences, "keep the look, share the header", dark by default, one PR. The site is one menu
over four shells today; Story 53.1 gives every page the one header and the dark default behind a flag, and Story 53.2
fixes what a reader on a phone or with a screen reader meets. **HARD boundaries:**
- One header component; no layout and no other station carries a copy of the menu (pyforge-herald:AD-23, amended 2026-11-22).
- The herald pages keep their display headlines, hero and full-width page.
- Authored poster and deck twins are not rewritten, and the Kedro-Viz mount is never written to.
- The Vizro export's and the marketplace's own markup and colours are atlas's and steward's (atlas Story 49.1, steward
  Story 130.2); herald only gives their pages the header at assembly.

### Story 53.1: Every page carries the one header, and dark is the default

As a reader who moves between the docs, the dossier, the boards and the marketplace,
I want the same header on every page, with the menu, search and the theme toggle, and dark when I have chosen nothing,
So that the site reads as one product and I never lose my way back.

**Type:** feature • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-63; FR-15.1 ← CAP-63; pyforge-herald:AD-23 (amended 2026-11-22)
**Flag:** `pyforge.herald.site_shell` (openfeature-file; on in production, staging and dev; off keeps each shell's own header and the system-scheme default)
**Surface:** `docs-site/src/components/**`, `docs-site/src/layouts/**`, `docs-site/src/lib/**`, `docs-site/src/styles/**`, `docs-site/astro.config.mjs`, `docs-site/scripts/**`, `docs/map.yaml`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, the two flag-contract tests, `src/shared/packages/pyforge-herald/tests/**`
**Spec:** `planning-artifacts/specs/spec-53-1-every-page-carries-the-one-header-and-dark-is-the-default.md`
**Given** the docs carry Starlight's header, the herald pages one of their own with no search or theme toggle, and the mounted Vizro and marketplace pages none, and a reader with no stored theme gets the system scheme
**When** the flag is on and the site is built
**Then** every HTML page the site serves, redirect stubs and authored twins excepted, holds the one header (`data-pf-header`) with the registry's menu grouped by section, the search control and the theme toggle, one `<main>` and a skip link; a page with no stored theme resolves to dark; each door on the home carries its registry description; and sidebar groups other than the current page's start closed
**And** with the flag off the built pages match today's shells, and `pages-check` exits 0 in both states
**Status:** done

### Story 53.2: Every page reads at phone width and names itself

As a reader on a phone, or with a screen reader,
I want the status tables to fit my screen and every page, frame and date to say what it is,
So that nothing on the site needs a sideways scroll or a guess.

**Type:** fix • **Effort:** M • **Deps:** S-53.1 • **FR/AD:** spec-pyforge-herald CAP-63; FR-15.2 ← CAP-63; no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `docs-site/src/pages/**`, `docs-site/src/components/**`, `docs-site/src/lib/**`, `docs-site/src/styles/**`, `docs/**` (page titles and descriptions), `src/shared/packages/pyforge-herald/tests/**`
**Spec:** `planning-artifacts/specs/spec-53-2-every-page-reads-at-phone-width-and-names-itself.md`
**Given** the fleet board's table is 674 px wide in a 343 px column, snapshot times print as ISO strings, gallery frames have no `title`, 31 viewer pages have no `h1`, 172 pages have no description, and a sidebar label prints a story id
**When** the site is built
**Then** the status and CI pages fit a 375 px viewport, every `<time>` prints a readable date with the ISO form in `datetime`, every gallery `iframe` has a title, every viewer page an `h1`, every page a `meta name="description"`, and no sidebar label or status badge prints a story id
**And** herald's live-tree half passes, with a test that fails by name for each
**Status:** done

### Story 53.3: Kedro-Viz opens under the site header, with a way back

As a reader who opens Kedro-Viz from the site's menu,
I want the pipeline graph under the same header as every other page,
So that I can get back to the site without the browser's back button.

**Type:** feature • **Effort:** S • **Deps:** S-53.1 • **FR/AD:** spec-pyforge-herald CAP-63 (amended 2026-11-22); FR-15.1 ← CAP-63; pyforge-herald:AD-23 (as amended 2026-11-22; AD-21 rule 5 holds: the export is mounted verbatim)
**Flag:** `pyforge.herald.site_shell` (Story 53.1's flag; off, the menu links the app itself and no framed page is built)
**Surface:** `docs-site/src/pages/herald/pipelines/**`, `docs-site/src/lib/**`, `docs-site/scripts/pages.mts`, `docs-site/README.md`, `src/shared/packages/pyforge-herald/tests/**`
**Spec:** `planning-artifacts/specs/spec-53-3-kedro-viz-opens-under-the-site-header-with-a-way-back.md`
**Given** the menu's Kedro-Viz link lands on upstream's app, which carries no header and no link back to the site (the gap Story 53.1's review recorded), and a board steward's `deploy static` mounts under `dashboard/` gets no header either
**When** the flag is on and the site is built with a Kedro-Viz export in the build input
**Then** `herald/pipelines/index.html` carries the one header, a `<main>`, an `h1` and a skip link, frames `dashboard/kedro-viz/` and links the app by itself; the menu, the home's door, the sidebar and the overview's tile open that page; the export's own files are byte for byte what was mounted; every other page mounted under `dashboard/` carries the header; and `pages-check` names an export mounted with no framed page
**And** with the flag off, or with no export, no framed page is built and the menu is as before; herald's live-tree half passes
**Status:** done

## Epic 54: deck pull --commit commits, and three CLI defects close (spec-pyforge-herald CAP-1, CAP-4, CAP-11, CAP-12, CAP-13, CAP-38, CAP-54)

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The code review of main `7da08791f3` left herald one open row below high, `DW-herald-review-2026-11-24-1`: one defect the session lead confirmed and three a reviewer reported.
**HARD boundaries:**
- Every defect is reproduced first, by a test that fails on the tree as it stands; one the tree does not show is closed as not a defect, with its reason in the story spec, and no code moves for it.
- No flag, and no capability text moves; `contract.md`'s exit-code table is the judge of an exit code.
- No model, migration or stored row is rewritten, and `.gitignore` keeps `/.herald/` ignored.
- The SKF-compiled station skill under `.claude/skills/pyforge-herald/` is not edited.

### Story 54.1: herald deck pull --commit commits, and three CLI defects are closed

As the operator who pulls a designed deck back and records what shipped,
I want `deck pull --commit` to commit, a ship from the checkout that holds the day's record to keep the day's figures, a malformed date refused when I enter it, and a misused flag to exit as a usage error,
So that no herald command fails after it has recorded its state, loses what I entered, or reports success for nothing.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-1, CAP-4, CAP-11, CAP-12, CAP-13, CAP-38 and CAP-54 (each realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: `deck pull --commit` commits what it pulled, a ship sends the day's recorded figures, a date is checked when it is entered, and a flag misuse exits with the documented code)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/local_ship.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/claims.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/notices.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_pipeline.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_pull.py`, `src/shared/packages/pyforge-herald/tests/unit/test_local_ship.py`, `src/shared/packages/pyforge-herald/tests/unit/test_webhook.py`, `src/shared/packages/pyforge-herald/tests/unit/test_claims.py`, `src/shared/packages/pyforge-herald/tests/unit/test_notices.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_success.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_notice_epic10.py`, `src/shared/packages/pyforge-herald/tests/unit/test_cli_progress.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_exports_handlers.py`
**Spec:** `planning-artifacts/specs/spec-54-1-herald-deck-pull-commit-commits-and-three-cli-defects-are-closed.md`
**Given** `deck pull --commit` passes `.herald/bridge-state.json`, which `.gitignore` excludes, to `git add` after the etag is recorded; the on-ship body carries a station and a narrative and the handler upserts the day's record with every omitted field defaulted; `success create --shipped-date` and `notice author --deadline` store the string as given; `progress --update` with no positional station lists and exits 0; and `deck exports` on an unknown slug exits 1 (`DW-herald-review-2026-11-24-1`)
**When** each of the five is reproduced by a failing test, and each one reproduced is fixed: the commit set is the deck directory alone, the etag is recorded after the commit, and a pull that stages nothing makes no commit; `herald-ship-local` sends the day's recorded compute, token and wall-clock figures and shipped capabilities in its on-ship body, read from the progress store under `--repo-root`, and the handler's specified same-day replace (`webhook.py`) is unchanged; a date that is not `YYYY-MM-DD` is refused at entry and a stored malformed `shipped_date` is left out of a ranged listing; `progress --update` with no station is a usage error; and `deck exports` on an unknown slug exits with the code `contract.md` documents
**Then** `deck pull --commit` commits the deck, a commit that fails leaves the etag unrecorded, a deck that already matches HEAD is reported as not committed (`(nothing to commit)`, exit 0) with its etag recorded, a same-day ship from the checkout that holds the day's record keeps the figures already recorded, a malformed `--shipped-date` or `--deadline` exits 1 and stores nothing, `progress --update` with no station exits 2 and writes nothing, `deck exports` on an unknown slug exits 2 as `contract.md` documents for `DeckUsageError`, and herald's package half passes
**And** all five were reproduced and none is closed as not a defect; a ship from a checkout other than the one that holds the day's record still resets the day's figures, and the compiled station skill's stale `--commit` sentence is not edited here (`DW-herald-54-1-1`)
**Status:** done

## Epic 55: The dossier states the present (spec-pyforge-herald CAP-64; CAP-46 amended)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "can we clean up the content, remove old historical items make it current only and do a full overhaul to ensure accuracy, readability and relevance", by a "Fresh source read", with the page "also meant to introduce the fleet to a newcomer" and left as "status plus per-station facts". A read of the live dossier against main `c5fbba0bb4` found its counted figures current and its prose not: about sixty lines told of earlier reads, counts typed into sentences had drifted, and one note pointed at a page that does not exist.
**HARD boundaries:**
- The A→B section and § 10 keep their `asserts:` and their one date; `test_dossier_cutover_claims.py` is not loosened.
- No flag: documentation, and one more counted figure on a page that already shows counted figures.
- The dossier's components and look do not change, and the removed history gets no second page.
- The convention gaps the cross-fleet section listed are not fixed here; each is its owning station's chain.

### Story 55.1: The dossier is rewritten from a fresh read of the source, to one outline, with no history

As an operator, or someone meeting the fleet for the first time,
I want the dossier to say what each station is for, how it is driven and what holds it, as the tree stands today,
So that I can trust a sentence on the page without asking which earlier read of the code it came from.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-64 (minted) and CAP-46 (amended: the `stories_open` key); FR-12.6 ← CAP-64; FR-12.5 ← CAP-61, CAP-46 (amended); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation, and a count the measurer adds to a page that already shows counts)
**Surface:** `docs-site/src/content/dossier/dossier.yml`, `docs-site/src/content/ci-status.json`, `docs-site/scripts/verify_claims.py`, `docs-site/README.md`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py`, `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`
**Spec:** `planning-artifacts/specs/spec-55-1-the-dossier-is-rewritten-from-a-fresh-read-of-the-source-to-one-outline-with-no-history.md`
**Given** the dossier's station sections and its cross-fleet section tell of earlier reads of the source, type counts the build does not measure, and carry notes left unverified, while its stats bands are counted at build
**When** each station and the kernel is read again from source on one day, each station section is written to one outline (a plain account of what the station is for, then Commands, MCP face, State, Relationships and Held by tests), the cross-fleet section is removed, the measurer gains `stories_open`, and the CI-surfaces snapshot is taken again
**Then** the dossier's sections are the A→B cutover, the shared spine, the eight stations and § 10; no block names an earlier read; no running text types a comma-grouped figure; every station stats band shows stories open over blocked, counted from its ledger; and herald's live-tree half passes with tests that fail by name on each of those
**And** the A→B section's and § 10's `asserts:` still resolve true against the ledgers, the flag tree and the capability ledger, and the site builds (`pages-check`)
**Status:** done

## Epic 56: Herald's exit codes are held to their declared domain (spec-pyforge-steward:CAP-184; spec-pyforge-herald CAP-62, CAP-13)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26, on the convention gaps the removed cross-fleet section of the dossier listed: "rederive the open convention gaps and fix them all", then, on the list of those that need no further ruling, "Yes, start them". Steward Story 142.1 declares the `herald` exit-code domain; this Epic binds herald's suite to it and corrects the refusal message that names a command herald does not have.
**HARD boundaries:**
- No exit code herald returns changes, and its exit constants stay literals its `contract.md` test reads.
- No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 56.1: Herald's exit codes are held to their declared domain

As an operator refused a write, or a maintainer of herald's exit contract,
I want a refusal that names where a role is really read from, and a test that fails when herald's error map differs from the `herald` domain,
So that I am not sent to a command that does not exist, and herald's numbers are declared beside the fleet's others.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-184 (the declaration; amended 2026-11-26), spec-pyforge-herald CAP-62 (the public contract; realized, no text change) and CAP-13 (the operations surface; realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a test holds numbers the code already uses, and stale text is corrected)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/test_exit_codes_match_the_exit_declaration.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/auth.py`, `src/shared/packages/pyforge-herald/tests/unit/test_auth.py`
**Spec:** `planning-artifacts/specs/spec-56-1-herald-s-exit-codes-are-held-to-their-declared-domain.md`
**Given** herald's exit codes are declared only in herald, and the role refusal names `herald auth login`, which is not a command
**When** the meta-test is added and the refusal names `HERALD_TOKEN` and `~/.herald/config`
**Then** the test fails when the error map or the default code differs from the `herald` domain, and `test_auth.py` fails when the refusal names a `herald auth` command
**And** no exit number changes, and a refused write still raises `OperatorAuthorizationError` and exits 1
**Status:** done

## Epic 57: Herald's verbs take both spellings for JSON (spec-pyforge-steward:CAP-185)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station). Steward Story 144.1 adds the shared helper; this Epic has herald's parser call it.
**HARD boundaries:**
- Nothing is renamed or removed: every invocation that parsed before parses the same way.
- No flag, no capability text of `spec-pyforge-herald` moves, and the compiled station skill is not edited.

### Story 57.1: Herald's verbs take both spellings for JSON

As a caller scripting more than one station,
I want herald's verbs to take `--format {text,json}` as well as `--json`,
So that the same spelling works on every station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-185 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`
**Spec:** `planning-artifacts/specs/spec-57-1-herald-s-verbs-take-both-spellings-for-json.md`
**Given** herald's verbs take `--json` and not `--format {text,json}`
**When** its parser builder calls `pyforge.core.cli_output.align_json_options`
**Then** each such verb also takes `--format {text,json}` with the same result, and `contract.md` lists it
**And** every invocation that parsed before parses the same way, and herald's contract test passes
**Status:** done

## Epic 58: Herald's suite runs under xdist, its site builds in one worker (spec-pyforge-steward:CAP-175)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records). Herald's two halves each run as one pytest process; the live half is the longest lane of a full preflight and the critical path of a PR's CI.
**HARD boundaries:**
- No two Astro builds run at once in one `docs-site/` tree.
- No test is deleted, skipped or re-marked; the coverage reports and floors are the same. No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 58.1: Herald's suite runs under xdist, its site builds in one worker

As the operator whose PR waits on `herald-live-test`,
I want herald's halves to run under xdist with every module that builds the site in one group, and the live half's CI job in two shards,
So that 650 tests stop waiting on one core behind the site builds.

**Type:** chore • **Effort:** M • **Deps:** steward 124.1, steward 124.2 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (herald's feature and its two suite tasks), `pixi.lock`, `environment.yaml`, `src/shared/packages/pyforge-herald/tests/conftest.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py` (new), `.github/workflows/pyforge-station-tests.yml` (the `herald-live-test` job)
**Spec:** `planning-artifacts/specs/spec-58-1-herald-s-suite-runs-under-xdist-its-site-builds-in-one-worker.md`
**Given** `d039bc7de3`, where `pyforge-herald-live-test` is one process: `812 passed` in 230 s alone, 441 to 471 s inside a full preflight, 263 to 425 s as the CI job; about 160 s are tests that run `astro build` with `docs-site/` as their working directory
**When** `pytest-xdist` is in herald's environment, both halves pass `-n auto --dist loadgroup`, each module that names the build helper `tests/meta/pages_astro.py`, the one module that runs Astro, carries one shared `xdist_group`, and the `herald-live-test` job runs as two `pytest-split` shards whose coverage reports the gate merges
**Then** each half passes with the passed and skipped counts it had, the live half takes under 210 s alone on 16 threads (its builds, about 180 s, still run in turn in the one tree), the package half under 25 s, and herald's coverage gate passes on the merged reports
**And** a test holds that no herald test module starts Astro or a node package runner without the build helper, and that every test of a module naming the helper carries the group
**Status:** done

## Epic 59: Herald's site builds run side by side, each worker in its own copy of docs-site (spec-pyforge-steward:CAP-175)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approved", on the root-cause breakdown and plan steward's Dream entry of 2026-11-26 records). Herald's live half is the critical path of a full preflight because its site builds run one after another in one worker.
**HARD boundaries:**
- No two Astro builds run at once in one tree, and no test's build writes the real `docs-site/`.
- No test is deleted, skipped or re-marked; the coverage reports and floors are the same. No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 59.1: Herald's site builds run side by side, each worker in its own copy of docs-site

As the operator whose preflight and PR wait on herald's live half,
I want each xdist worker to build the site in its own copy of `docs-site/`, and the tests of a module that builds to share a worker by the module fixtures they use,
So that herald's 25 or so builds run side by side instead of one after another.

**Type:** chore • **Effort:** M • **Deps:** herald 58.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py`, `src/shared/packages/pyforge-herald/tests/conftest.py`, `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py`
**Spec:** `planning-artifacts/specs/spec-59-1-herald-s-site-builds-run-side-by-side-each-worker-in-its-own-copy-of-docs-site.md`
**Given** `pyforge-herald-live-test` takes 189 s alone and 465 s in a full preflight, its builds (162 s alone) in one worker because each writes the one `docs-site/` tree; three builds in private copies ran side by side in 7.5 s where one takes 6.4 s, and wrote identical sites
**When** `pages_astro` gives each worker a copy of the repository for building (links, `docs-site/`'s sources copied, `node_modules/` a directory of links), every build helper runs Astro there, and `tests/conftest.py` groups a builder module's tests by the module-scoped fixtures they use
**Then** the live half passes with the counts it had and takes under 90 s alone on 16 threads
**And** no test's build writes the real `docs-site/`, two builds never share a copy at once, and a test holds that every build helper runs in the worker's copy
**Status:** done

## Epic 60: Herald's build groups hold only the builds their tests share (spec-pyforge-steward:CAP-175)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator rulings of that day ("rebalance the uneven live-test shards next"; scope "Durations, herald and steward"). Herald's longest live shard on CI is held by its two heaviest xdist build groups, which join builds their tests need not share.
**HARD boundaries:**
- No assertion is removed or weakened; no test is skipped or re-marked; the coverage reports and floors are the same.
- No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 60.1: Herald's build groups hold only the builds their tests share

As the operator whose PR waits on herald's longest live shard,
I want each build of a builder module to be its own module fixture, and each test to read only the builds it checks,
So that herald's heaviest xdist groups hold one build each and no longer set the length of a shard.

**Type:** chore • **Effort:** S • **Deps:** herald 59.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`
**Spec:** `planning-artifacts/specs/spec-60-1-herald-s-build-groups-hold-only-the-builds-their-tests-share.md`
**Given** the agent-surface module's five builds share one lazy fixture and so run in turn on one worker (52.9 s), and the one-generator module joins two builds through one test and keeps a self-building comparison in `built`'s group (47.5 s)
**When** each build is its own module fixture, a test that reads two builds becomes one test per build, and the built-from comparison makes both its builds
**Then** no herald xdist group holds more than one build of its module's fixtures, and the live half passes with every assertion it had
**And** no test is skipped or re-marked, and the coverage reports and floors are the same
**Status:** done

## Epic 61: Herald's test builds keep the docs pages they already rendered (spec-pyforge-steward:CAP-175)

Minted 2026-11-27 from the station Dream's entry of the same date on the operator rulings of that day ("herald's Astro builds", then "Keep going"). Each of herald's test builds renders all 94 docs pages again, and the Kedro-Viz mount empties Astro's content store whenever the tests switch it.
**HARD boundaries:**
- The Pages build renders every page as before, and a build that keeps pages writes the same site.
- No assertion is removed or weakened; no test is skipped or re-marked. No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 61.1: Herald's test builds keep the docs pages they already rendered

As the operator whose PR waits on herald's live half,
I want a test build to keep each docs page an earlier build in the same copy already rendered from the same source and pipeline,
So that herald's 20 or so test builds stop rendering all 94 docs pages each time.

**Type:** chore • **Effort:** S • **Deps:** herald 59.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs-site/src/loaders/shelf-docs-loader.ts`, `docs-site/astro.config.mjs`, `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py`, `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py`, `src/shared/packages/pyforge-herald/tests/unit/test_shelf_docs_loader_reuse.py` (new), `planning-artifacts/specs/spec-pyforge-herald/contract.md` (the new variable), `docs-site/README.md` (the loader's entry), `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-61-1-herald-s-test-builds-keep-the-docs-pages-they-already-rendered.md`
**Given** each of herald's test builds spends 4.3 of its 7 s rendering all 94 docs pages, and 6 of 16 measured test builds emptied Astro's content store because the Kedro-Viz mount changed the config's redirects
**When** `PAGES_REUSE_RENDERED_DOCS` is on: the docs loader keeps a page whose source, path and rendering pipeline (the config, the link plugins, the loader, the base path and the repository link) match the stored digest, each set of redirects keeps its own content store, and herald's test builds turn it on
**Then** a second build in the same copy keeps all 94 pages and writes the same site, and herald's live half takes less time and CPU than with the variable off
**And** with the variable off, as in the Pages build, every page renders; either way a page that is gone leaves the store; the contract lists the variable
**Status:** done

## Epic 62: Herald's two-builds test names what differs (spec-pyforge-steward:CAP-175)

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of that day ("Do this task here: Herald's two-builds test names what differs"). The test that holds two builds byte-identical failed once on CI naming only `pagefind/pagefind-entry.json`, and its message did not say how the file differed.
**HARD boundaries:**
- The assertion is the same; no test is skipped or re-marked.
- No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 62.1: Herald's two-builds test names what differs

As the operator reading a red herald shard,
I want the two-builds test's failure to show how each differing file differs,
So that a one-off difference can be traced from the log that recorded it.

**Type:** chore • **Effort:** S • **Deps:** herald 61.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py`, `src/shared/packages/pyforge-herald/tests/unit/test_pages_astro_differences_report.py` (new), `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-62-1-herald-s-two-builds-test-names-what-differs.md`
**Given** the two-builds test failed once on CI (PR #2431, job 140707620970) naming only `pagefind/pagefind-entry.json`, passed on re-run, and did not recur in 23 local builds
**When** `pages_astro.differences_report` names every differing path and shows a unified diff of the first few (a binary file's size and sha256), and the test's assertion carries it as its message
**Then** a failure shows how each differing file differs, and the assertion holds exactly what it held
**And** no test is skipped or re-marked
**Status:** done

## Epic 63: Herald's site-shell group holds only its own build (spec-pyforge-steward:CAP-175)

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of that day ("Herald shards"). On the runner, `test_site_shell.py`'s `shell` xdist group held its fixture's build, a test's own build and two pages-check runs in turn, about 55 s of herald's longest live shard.
**HARD boundaries:**
- No assertion is removed or weakened; no test is skipped or re-marked.
- No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 63.1: Herald's site-shell group holds only its own build

As the operator whose PR waits on herald's longest live shard,
I want a test that builds a site of its own to take no module fixture of its module,
So that its build runs on a free worker instead of after its group's build on the same one.

**Type:** chore • **Effort:** S • **Deps:** herald 60.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/test_site_shell.py`, `src/shared/packages/pyforge-herald/tests/meta/test_site_builders_share_a_worker.py`, `tests/durations/pyforge-herald.json`, `planning-artifacts/specs/spec-53-3-kedro-viz-opens-under-the-site-header-with-a-way-back.md` (the test's new name), `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-63-1-herald-s-site-shell-group-holds-only-its-own-build.md`
**Given** `test_53_3_no_framed_page_without_the_export_or_without_the_shell` reads `shell` for one check and then builds a site of its own, so on the runner its 16.0 s build ran after the group's 25.6 s build, on the same worker
**When** it becomes `test_53_3_no_framed_page_without_the_export` (the check on `shell`) and `test_53_3_no_framed_page_without_the_shell` (the build, with no module fixture), and the durations file names both
**Then** the `shell` group holds one build, and a guard reds any test of a builder module that takes one of its module fixtures and starts a build of its own
**And** every assertion holds as before, and no test is skipped or re-marked
**Status:** done

## Epic 64: Herald's site builds write Pagefind's files whole under load (spec-pyforge-steward:CAP-175)

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of that day ("Do this task here: Root-cause herald's two-builds Pagefind flake"). Pagefind 1.5.2's service mode can answer before its writes reach disk, and Starlight then kills it, so a build under load can leave a Pagefind file empty.
**HARD boundaries:**
- No test changes; nothing in the lock moves but Pagefind's packages.
- No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 64.1: Herald's site builds write Pagefind's files whole under load

As the operator reading a red herald shard or preflight,
I want the site build's search index written whole however busy the machine is,
So that the two-builds test fails only when two builds really differ.

**Type:** chore • **Effort:** S • **Deps:** herald 62.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs-site/package-lock.json`
**Spec:** `planning-artifacts/specs/spec-64-1-herald-s-site-builds-write-pagefind-s-files-whole-under-load.md`
**Given** Starlight runs Pagefind's service with `writeFiles` then `close()`, and Pagefind 1.5.2 under load left `pagefind-entry.json` or `wasm.unknown.pagefind` empty in 6 of 192 probe runs
**When** the lock moves `pagefind`, `@pagefind/default-ui` and the seven platform binaries to 1.6.0, which fixed truncated service-mode output
**Then** the probe writes every file whole in 768 runs, and the two-builds test passes 16 times out of 16 with every core busy
**And** no test changes, and nothing else in the lock moves
**Status:** done

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch→epics` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this epics. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-25

`arch→epics` edge after the spine re-stamp of 2026-09-25. Epic 26 / Story 26.1 minted from
steward's 2026-09-25 consolidation (`spec-python-foundry-cutover` fnd:CAP-14 — the dossier as the
cutover's control plane; steward index row 67.6). Every Story heading still maps 1:1 to a
`sprint-status-ledger.yaml` key; the Tier-3 feed was repaired from the tracked twin first
(stale-slug orphans dropped). Frontmatter repaired: the Fold provenance block had sat inside the
YAML fence since the 2026-09-17 fold (unparseable); it now follows the H1, as in steward and
scribe. `updated:` bumped.

## Currency reconciliation — 2026-09-27

`arch→epics` edge after the spine re-stamp of 2026-09-27, which added AD-21. Epic 27 (Stories
27.1–27.4) was minted from `spec-pyforge-herald` CAP-52 — the docs site matches BMAD-METHOD's
pattern — which registers FR-8.1..FR-8.4 in the PRD. Every Story heading still maps 1:1 to a
`sprint-status-ledger.yaml` key: the four `27-N` keys, `epic-27` and `epic-27-retrospective` went
into the Tier-3 feed, and `sprint-ledger-sync` wrote the twin. The feed and the twin carried the
same 158 keys before the mint, so no repair was needed. Two stale records in this file were fixed
in the same pass. Story 26.1's inline status read `backlog` for a story that landed on 2026-09-26
(`df7a651aa9`). The Epic List table stopped at E22 with a 48-story total; it is regenerated from
the ledger (27 epics, 110 stories, 105 done), and `epicCount`/`storyCount` are re-measured.
`updated:` bumped.

**Amended the same day — two operator rulings on the first mint (`815132515c`; D7 and D8 on the
Spec memlog).** D7: docsite's whole output mounts under `/herald/` (the dossier page is
`/herald/dossier/`), and every HTML path it served at the Pages root gets a redirect page to its
`/herald/` home — 44 pages, derived from the `herald/` tree. `/` is the one named exception,
because Starlight's landing owns it and links to `/herald/`. Story 27.2 is rewritten to match. D8:
`pr-preflight` runs the Pages build check only when a diff touches `docsite-check.yml`'s paths, a
selection read from the workflow file by steward Story 71.2 (`spec-pyforge-steward:CAP-159`), so
there is no second path list. Story 27.2 therefore leaves `pr-preflight`'s `site-check` leg
alone, and new Story 27.5 (FR-8.5) swaps that leg for `pages-check`. 27.5's ledger key is minted
`blocked` until 71.2 lands, and the operator flips it. The `docs/**` and `docs-site/**` path
filters on `docsite-check.yml` move from 27.4 to 27.2, where the lane starts building `docs/`.
The Tier-3 feed took the one new key, and `sprint-ledger-sync` wrote only that key and the
`# stories:` header to the twin. The Epic List table and `storyCount` are re-measured: 111
stories, 105 done.

## Currency reconciliation — 2026-09-28

`arch→epics` edge after the spine re-stamp of 2026-09-28, which amended AD-4 (one dated version per
export kind). Epic 28 (Stories 28.1–28.2) was minted from `spec-pyforge-herald` CAP-53, *each deck
keeps one current version of each export*, which registers FR-9.1..FR-9.2 in the PRD. Every Story
heading still maps 1:1 to a `sprint-status-ledger.yaml` key: the two `28-N` keys, `epic-28` and
`epic-28-retrospective` went into the Tier-3 feed, and `sprint-ledger-sync` wrote the twin. The feed
and the twin carried the same 165 keys before the mint, so no repair was needed. The Epic List
table and `epicCount`/`storyCount` are re-measured: 28 epics, 113 stories, 105 done. `updated:` bumped.

## Currency reconciliation — 2026-09-28 (night)

`arch→epics` edge after the spine's second 2026-09-28 re-stamp (§ Currency reconciliation —
2026-09-28 (night)), which added AD-22 and amended AD-3, AD-12 and AD-21. Epics 29–32 decompose
`spec-pyforge-herald` CAP-54..CAP-57 (FR-10.1..FR-10.6), all from the Dream's 2026-09-28 (night)
entry: Epic 29 (Stories 29.1–29.2, CAP-54), Epic 30 (30.1–30.2, CAP-55), Epic 31 (31.1–31.2,
CAP-56) and Epic 32 (32.1, CAP-57). Stories 29.1 and 29.2 are minted `blocked` until steward
Story 74.1 lands; the operator flips them. Every other new story is `backlog` behind station-local
`Deps:` (S-27.2, S-28.1, S-28.2 and Epic 29's own). Each `type: feature` story carries a flag block
under `spec-feature-flag-governance`, and Story 31.2 carries `flag-exempt: docs-only`. Every Story
heading still maps 1:1 to a `sprint-status-ledger.yaml` key: the seven story keys, `epic-29` to
`epic-32` and their four retrospectives went into the Tier-3 feed, and `sprint-ledger-sync` wrote
the twin. The Epic List table and `epicCount`/`storyCount` are re-measured: 32 epics, 120 stories,
105 done. `updated:` bumped.

## Currency reconciliation — 2026-10-07

`arch→epics` edge after the spine re-stamp of 2026-10-07 (its § Currency reconciliation — 2026-10-07), which added and
amended no AD. Validated against that section: Story 27.1 still maps to FR-8.1 / AD-21, Story 28.1 to FR-9.1 / AD-4
(amended 2026-09-28), and Stories 35.1–35.2 to the FRs that shipped each deferred-work row, under AD-2 and AD-3 as
written. No epic or story is added, and no story's status or text changes. The spine's one recorded divergence, the
untracked `docs-site/src/lib/site-url.mjs` (FR-8.1, AD-21), is not decomposed here; it needs its own fix story. Every
Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key (124 headings, 124 story keys). Two stale records were
fixed in the same pass. The Epic List table stopped at E32 and still showed E27 with no story done; it now matches the
ledger, measured with `fleet_scan.parse_sprint_status`: 35 epics, 124 stories, 108 done. `epicCount` and `storyCount`
are re-measured to match. `updated:` bumped.

## Currency reconciliation — 2026-10-10

`arch→epics` edge after the spine's § Currency reconciliation — 2026-10-10. That section added and amended no AD, and
records the operator's 2026-10-10 ruling on Story 19.2 against AD-14 and AD-13/AD-17 as built. Validated here:
- Story 19.2's re-scoped block (above) binds CAP-38/CAP-39, AD-14 and AD-13/AD-17, and keeps its heading, its ledger key
  and its `blocked` status.
- Epic 19 gains one dated re-scope line, and its HARD boundaries are unchanged.
- No epic or story is added.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 128 headings and 128 story keys, measured with
`fleet_scan.parse_sprint_status`, which also counts 35 epic keys and 126 stories done. `updated:` bumped.

## Currency reconciliation — 2026-10-10 (later)

Two operator acts on the same day, recorded in `spec-pyforge-herald/.memlog.md`. No CAP, FR or AD moves, so the PRD
and the spine are not re-stamped.
- **Story 19.2's gate cleared.** Steward 86.1 is `done` on main (PR #2056, merge `7d8ab99e88`), so the pre-authorised
  flip ran: `19-2-…` moved `blocked -> backlog`, and its spec moved to `ready-for-dev`. AC7 now reads "unchanged by this
  story" (`git diff origin/main...HEAD`), because a `bump-pixi-version` run on `main` rewrites the workflow's three
  registered pins. Epic 19 gains a dated *Gate cleared* line, and its HARD boundaries are unchanged.
- **Epic 36 / Story 36.1 minted** (fix, no CAP, no flag, `Deps: S-19.2`) from the operator's ruling "Archive after
  19.2" and the Dream's 2026-10-10 (live demo archive) entry. `epic-36`, `epic-36-retrospective` and the story key went
  into a worktree-local Tier-3 feed, and `sprint-ledger-sync --project herald --allow-regression` wrote the twin. It
  named one regression, the approved 19.2 flip, and nothing else.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 129 headings and 129 story keys, measured
with `fleet_scan.parse_sprint_status`, which counts 36 epic keys and 126 stories done. Two stale cells in the Epic List
table are fixed in the same pass: E31 and E32 now read 3/3, matching the ledger. `epicCount` and
`storyCount` are re-measured. `updated:` bumped.

## Currency reconciliation — 2026-10-10 (sidecar)

The operator's ruling "Via the sidecar (Recommended)" (verbatim in `spec-pyforge-herald/.memlog.md`) re-scopes Story
19.2 a second time. No CAP, FR or AD moves, so the PRD and the spine are not re-stamped.
- **Story 19.2's host** runs from `platform-dev`, and herald's webhook runs in steward's mcp-host sidecar, which the
  host forwards to (steward Story 87.3). AD-14 as built holds: the host is the one entry, and the sidecar is steward's
  process inside steward's trust boundary. AD-13/AD-17 hold: the store is still `.herald/herald.db`.
- **Its gate** is steward 87.3. The key moved `backlog -> blocked` through a worktree-local Tier-3 feed and
  `sprint-ledger-sync --project herald` (no `--allow-regression`), and the spec moved `ready-for-dev -> blocked`. It
  flips `blocked -> backlog` once 87.3 is `done` on main.
- Epic 19 gains a dated line; its HARD boundaries are unchanged.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 129 headings and 129 story keys, 36 epic keys.
No story or epic is added, so `epicCount` and `storyCount` are unchanged. One stale cell in the Epic List table is fixed
in the same pass: Story 27.5 landed on 2026-10-10, so E27 reads 6/6 and the total 129/127, matching the ledger
(`fleet_scan.parse_sprint_status`: 127 done). `updated:` bumped.

## Currency reconciliation — 2026-10-11

The operator's ruling "Mint a herald fix story (Recommended)" (verbatim in `spec-pyforge-herald/.memlog.md`) mints
Epic 37 / Story 37.1 (fix, no CAP, no flag, `Deps: S-19.2`) from the Dream's 2026-10-11 (portal without herald) entry.
No CAP, FR or AD moves, so the PRD and the spine are not re-stamped. `epic-37`, `epic-37-retrospective` and the story
key went into a worktree-local Tier-3 feed seeded from the tracked ledger, and `sprint-ledger-sync --project herald`
wrote the twin.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 130 headings and 130 story keys, measured with
`fleet_scan.parse_sprint_status`, which counts 37 epic keys and 128 stories done. `epicCount` and `storyCount` are
re-measured, and the Epic List table gains E37 (1/0). One stale cell is fixed in the same pass: Story 19.2 landed on
2026-10-11 (PR #2123, merge `ba613abab3`), so E19 reads 4/4 and the total 130/128, matching the ledger. `updated:`
bumped.

## Currency reconciliation — 2026-10-11 (later)

The operator's ruling "Gate all, clean herald (Recommended)" (verbatim in `spec-pyforge-herald/.memlog.md`) mints Epic
38 / Story 38.1 (fix, no CAP, no flag) from the Dream's 2026-10-11 (django-herald lint clean) entry. No CAP, FR or AD
moves, so the PRD and the spine are not re-stamped. The story waits on steward Story 93.1, which puts the `django-*`
portal packages under `lint-types`; marshal's `Deps:` parser is station-local, so the key is minted `blocked` and the
operator flips it once 93.1 is `done` on `main`. `38-1-…` (`blocked`), `epic-38` (`backlog`) and
`epic-38-retrospective` (`optional`) went into a worktree-local Tier-3 feed seeded from the tracked ledger, and
`sprint-ledger-sync --project herald` wrote the twin.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 131 headings and 131 story keys, measured with
`fleet_scan.parse_sprint_status`, which counts 38 epic keys and 130 stories done. `epicCount` and `storyCount` are
re-measured, and the Epic List table gains E38 (1/0). Two stale cells are fixed in the same pass: Stories 36.1 and 37.1
are `done` in the ledger, so E36 and E37 read 1/1 and the total 131/130. `updated:` bumped.

## Currency reconciliation — 2026-10-14

`arch→epics` edge after the spine's 2026-10-14 re-stamp (FR-11.1 / CAP-59; no AD added or amended, the tile lands on
AD-21). The operator's order of 2026-10-13 (team memory, the 2026-10-13 session close) mints Epic 39 / Story 39.1
(feature, flag `pyforge.herald.ci_surfaces_tile`) from the Dream's 2026-10-12 seed and its 2026-10-14 entry, once
steward Story 99.3 landed `pyforge steward ci status --json`. Epic 39 was reserved for this tile on 2026-10-12, so it
sits between Epics 38 and 40. `39-1-…` (`backlog`), `epic-39` (`backlog`) and `epic-39-retrospective` (`optional`)
went into a worktree-local Tier-3 feed seeded from the tracked ledger, and `sprint-ledger-sync --project herald` wrote
the twin.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 133 headings and 133 story keys, measured
with `fleet_scan.parse_sprint_status`, which counts 40 epic keys and 132 stories done. `epicCount` and `storyCount` are
re-measured, and the Epic List table gains E39 (1/0). Two stale cells are fixed in the same pass: Epic 40's mint
(2026-10-12) added no E40 row and did not bump the counts, so E40 is added at 1/1 (Story 40.1 is `done`), and Story
38.1 is `done` in the ledger, so E38 reads 1/1 and the total 133/132. `updated:` bumped.

## Currency reconciliation — 2026-10-14 (archivo-expanded)

Story 30.3 minted in Epic 30 from the Dream's 2026-10-14 (archivo-expanded) entry: a fix under `spec-pyforge-herald`
CAP-55 (Story 30.1), so no CAP, FR or AD moves and the Spec, PRD and spine are not re-stamped (`spec→prd→arch→epics`
is unchanged; this is an epics-only amendment). Epic 30 is `done`, and the operator's rule of 2026-10-04 puts a
fix-forward story under the epic it belongs to, never a new epic, so `epic-30` re-opens `done → in-progress` with the
new not-done story (doctor Story 41.5's reopen rule, `epic_reopened_by_new_story`), the one move
`ledger-regression-check` excuses. `30-3-every-react-deck-s-fonts-resolve-from-npm-and-its-lock-installs` (`backlog`)
went into a worktree-local Tier-3 feed seeded from the primary checkout's feed, and `sprint-ledger-sync --project
herald` wrote the twin.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 145 headings and 145 story keys, measured
with `fleet_scan.parse_sprint_status`, which counts 43 epic keys and 132 stories done. `storyCount` is re-measured (145 after the Pages redesign chain, Epics 41-43, merged first),
`epicCount` is unchanged at 43, the Epic List table's E30 row reads 3/2, and its Total row, which the Pages
redesign mint left at 133, now reads 145. `updated:` bumped.

## Currency reconciliation — 2026-11-01 (EGM fleet audit)

`arch→epics` edge after the spine's 2026-11-01 re-stamp, which moved no AD. The EGM fleet audit (marshal
Story 113.7; `research/egm-audit-2026-11-01.md`: 30 findings, 22 accepted, 8 rejected, 0 deferred) read
Epics 39-43 against CAP-58..CAP-61. `spec-pyforge-herald` re-derived CAP-47 and CAP-58..CAP-61 the same
day. The PRD amended FR-8.6, FR-11.1, FR-12.1, FR-12.4 and FR-12.5 in place. Against those, this file
changed as follows:

- Story 42.4 (the status pages pin their snapshot lines) was minted into done Epic 42. It is a fix
  under CAP-59 and CAP-60 with no flag, carrying cluster HER-K4's test half (HER-M-Z4, HER-M-D4,
  HER-M-C4, HER-M-C5, HER-M-D6). It went in as `backlog`, which re-opened `epic-42`. It was implemented,
  reviewed and promoted to `done` the same day, so `42-4-…` and `epic-42` both read `done`.
- Append-only notes amend Story 42.1's Then line in place (the Lane 1 link only for an absolute
  `lane1.href`; HER-D-C2). They also amend Story 42.3's Then and And lines (`pages.mts`, and the absence
  grep scoped by inclusion as CAP-60 now states it; HER-D-R5, HER-D-C4).
- Story 40.1's rows stay the dated mint record. CAP-58's amended-by marker now says what replaced them.

No other epic or story moved. Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key:
152 headings and 152 story keys, all `done`, and 49 epic keys, all `done`. The Epic List table had
stopped at E46 with a 148 total. It is re-measured from the ledger: E42 reads 4/4, E47, E48 and E49 are
added at 1/1, and the total is 152/152. `epicCount` stays 49 and `storyCount` 152. `updated:` already
carries 2026-11-01 from the mint, and its AMENDED note is extended rather than re-keyed.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (arch -> epics), EGM audit, marshal Story 113.18.*

No story is minted. Its skill findings are parked on steward Story 29.5. No epic is added, and no story is renumbered.

## Currency reconciliation — 2026-11-10 (cutover readiness)

*Chain mint (spec → PRD → arch → epics), cutover readiness, herald unit.*

The fleet audit of 2026-11-10 (`research/cutover-readiness-audit-2026-11-10.md`) and the operator's rulings of that
day (`docs/dreams/pyforge-unifying-strategy.md`, the three 2026-11-10 entries) enter through the station Dream's
2026-11-10 (cutover readiness) entry. `spec-pyforge-herald` minted CAP-62 and amended CAP-46, each `(ready 2026-11-10)`,
and logged fourteen decisions that Story 50.1 renders; the mint's review added a fifteenth on 2026-11-11, giving CAP-44,
CAP-52, CAP-53, CAP-56 and CAP-61 their shipped markers. The PRD registered FR-14.1 ← CAP-62 (Feature Group 14) and
amended FR-12.5 (← CAP-61, CAP-46); the spine gains no AD. This file gains:

- Epic 50 (Stories 50.1 to 50.4), Epic 51 (Stories 51.1 and 51.2) and Epic 52 (Stories 52.1 and 52.2), each with its
  tracked story spec under `planning-artifacts/specs/`. Stories 50.1, 52.1 and 52.2 were minted `backlog`; Stories
  50.2, 50.3, 50.4, 51.1 and 51.2 were minted `blocked` on a forward dependency (their Deps name a story of a later
  epic; the 2026-11-10 policy for every station), each unblocked only with operator confirmation.
- `epic-50`, `epic-51` and `epic-52` (`backlog`), their retrospective keys (`optional`) and the eight story keys,
  written to the Tier-3 feed and promoted by `sprint-ledger-sync --project herald`.
- Rows for E50 (4/0), E51 (2/0) and E52 (2/0) in the Epic List table; the total reads 160/152.

Cross-station gates (steward 121.4, 121.7 and 124.1, marshal 117.2, doctor 56.5) are held by the single PR's
integration order and named in each story's own block; none is a ledger `blocked` row (the five `blocked` rows above
are same-station forward dependencies). No other epic or story moved.
Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key: 160 headings and 160 story keys, 152 of them
`done`, and 52 epic keys. `epicCount`, `storyCount` and `updated:` are re-stamped.

## Currency reconciliation — 2026-11-12 (cutover readiness, landed)

*Chain-currency cascade (arch -> epics), herald Story 50.2.* 2026-11-12: Stories 50.1, 50.3, 50.4, 51.1, 51.2, 52.1 and
52.2 are built and reviewed on branch `cutover-readiness-2026-11-10`, and Story 50.2 closes the chain on them
(`spec-pyforge-herald` CAP-46 and CAP-62 shipped, the Spec's three sections back, the PRD and spine re-stamped). The
Status lines above stay as minted until the change's ledger close promotes the eight keys (Tier-3 feed, then
`sprint-ledger-sync -- --project herald`, then `story-status-check`); no epic or story is added, and 160 Story
headings still map to 160 ledger keys. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-22 (the Pages site reads as one product)

*Chain-currency cascade (arch -> epics), CAP-63 mint.* 2026-11-22: Epic 53 and Stories 53.1 and 53.2 are minted under
`spec-pyforge-herald` CAP-63 (FR-15.1, FR-15.2; pyforge-herald:AD-23 amended); Story 53.3 (Kedro-Viz under the site
header) joined the same day on the operator's ask; 163 Story headings map to 163 ledger keys.
**Content changed:** Epic 53, this section and `updated:`.


## Epic 65: Herald's glossary names the audit's vocabulary (no capability text moves)

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's ruling of 2026-11-28, "accept all 18 and fix them in a single pr", on the EGM sample recorded in `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md` § Sample.
**HARD boundaries:**
- Each story fixes only the findings it names, each re-verified against the tree. No flag (fixes and chores).

### Story 65.1: Herald's glossary names M3, the design twin, the dev overlay and the token stream

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S15 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/glossary.md`
**Spec:** `planning-artifacts/specs/spec-65-1-herald-s-glossary-names-m3-the-design-twin-the-dev-overlay-and-the-token-stream.md`
**Given** the glossary lacks M3, design twin, dev overlay and token stream, and nothing maps the HER-M-*/HER-D-* ids to the 2026-11-01 audit research file
**When** pointer lines and the id mapping are added
**Then** herald's suites pass
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done


## Epic 66: Herald's skill citations are checked at their lines (no capability text moves)

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's ruling of 2026-11-28 ("Yes, one PR"): the stricter skill-citation test of EGM sample finding S59 (PR #2453) reaches herald.
**HARD boundaries:**
- No test is weakened; the [MANUAL] blocks and Carry-noted hand edits survive any rebuild. No flag (a chore).

### Story 66.1: Herald's skill citations are checked at their lines

As an agent reading the herald station skill,
I want its test to check each citation at its line, and the skill rebuilt where it drifted,
So that a cited line is the line the skill means.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `.claude/skills/pyforge-herald/**`, `src/shared/packages/pyforge-herald/tests/meta/**`, the files that pin the skill's versioned path, `.claude/skills/.export-manifest.json`, the SKF block of `AGENTS.md`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`
**Spec:** `planning-artifacts/specs/spec-66-1-herald-s-skill-citations-are-checked-at-their-lines.md`
**Given** the skill test checks only that a provenance line is in range
**When** it also checks each export name at its `source_line` and each `[AST:…]` anchor on a `def` or `class`, and the skill is rebuilt with `skf-update-skill` where that check finds drift
**Then** the stricter test passes on the live skill
**And** the station's suites, scribe's instruction-surface parity test and `bmad-estate-check` pass
**Status:** done

## Currency reconciliation — 2026-11-26 (the dossier states the present)

*Chain-currency cascade (arch -> epics), CAP-64 mint.* 2026-11-26: Epic 55 and Story 55.1 are minted under
`spec-pyforge-herald` CAP-64 (FR-12.6) and CAP-46 as amended (FR-12.5); no AD moves. The keys `55-1`, `epic-55` and
`epic-55-retrospective` go through the Tier-3 feed and `sprint-ledger-sync`.
**Content changed:** Epic 55, this section and `updated:`.


## Epic 67: Herald's outputs state the present and stay current (spec-pyforge-herald CAP-65, CAP-66; CAP-1, CAP-8, CAP-9, CAP-14, CAP-15, CAP-20..CAP-23, CAP-30, CAP-32, CAP-33, CAP-35, CAP-36, CAP-51, CAP-55 amended; CAP-4, CAP-17, CAP-24, CAP-25, CAP-29, CAP-31, CAP-34, CAP-48, CAP-50 retired)

Minted 2026-11-28 from the station Dream's entry of the same date on the operator rulings of 2026-11-28: "we want to update all the inforgraphics and powerpoint decks to match the latest code - you can remove historical referances make it current state"; "all of heralds work needs refresh = and this should became a repeatable task"; "include the herald docs pages too"; the repository is the source ("Repo-first"); "retire the four never-built decks" and, of deckcraft, "Retire it too"; "a raoadmap is needed to show progression and plan", from "repo data only"; "laptop plus cloud routine for check"; artifacts viewed, commented on and edited, "merge by hand - most flexibility"; and "Everything in one PR". Standalone Claude Design closes on 2026-12-14. The epic lands in one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.
**HARD boundaries:**
- Publishing to the operator's claude.ai account is the operator's act; nothing in the repository installs a schedule (CAP-47's rule).
- The currency check is advisory and never a pull-request gate; doctor, not herald, judges it (Charter §5).
- Deck sources stay tracked so B regenerates any deck from them; the infographic pptx and Marp pair stay; a pptx is re-exported only when its inputs change.
- No `pixi add` or `pixi update`; a lock change moves by `pixi lock` only.
- The roadmap's shipped-by-quarter progression is the only history any herald output shows.

### Story 67.1: The Design-only files herald keeps land in the repository

As an operator who keeps the decks after Claude Design closes,
I want the Design-only files herald keeps to be tracked in the repository,
So that nothing herald needs is lost when standalone Claude Design closes on 2026-12-14.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-1, CAP-30 (amended 2026-11-28); FR-16.5 ← CAP-1, CAP-30; pyforge-herald:AD-1 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `presentations/pyforge-warden/project/Warden Deck.dc.html`, `presentations/_design-systems/*/assets/**`, `presentations/_design-systems/_generator/**`, `presentations/agentic-sdlc/UPDATE-PLAN.md`
**Spec:** `planning-artifacts/specs/spec-67-1-the-design-only-files-herald-keeps-land-in-the-repository.md`
**Given** the files herald keeps from the 2026-11-28 Design backup exist in no git history: the Warden deck draft newer than the tracked `Warden Deck.dc.html`, four design-system photos, the design-system generator scripts and agentic-sdlc's `UPDATE-PLAN.md`
**When** they land after a staged-diff secret audit with local user names and e-mail-like strings removed, the Warden draft replacing the tracked copy
**Then** each path is tracked and equals the fetched copy apart from the removed names, and the generator regenerates each Design System artifact's sources from the mirror
**And** no deck moves, and no `pixi.toml`, code or test changes in this story
**Status:** done

### Story 67.2: Five decks retire to archive/presentations/

As a reader of the deck family,
I want the decks no station carries out of `presentations/`,
So that every deck the family lists is one someone keeps current.

**Type:** chore • **Effort:** M • **Deps:** — (cross-station: marshal Story 132.1, same PR: `scripts/fleet_scan.py` stops mapping and scoring the five) • **FR/AD:** spec-pyforge-herald CAP-23 (amended 2026-11-28); FR-16.5 ← CAP-1, CAP-30; pyforge-herald:AD-4 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `presentations/{deckcraft,presenton-pixi-image,unity-data-stack,wasm-analytics-stack,six-quarter-roadmap}/**`, `archive/presentations/**`, `presentations/README.md`, `.gitignore`, `src/shared/packages/pyforge-herald/src/pyforge/herald/deck_pipeline.py`, `src/shared/packages/pyforge-herald/tests/**`, `tests/durations/pyforge-herald.json`, `docs-site/**`, `_bmad-output/PROJECTS.md`, `_bmad-output/EXEMPLAR-STANDARD.md`
**Spec:** `planning-artifacts/specs/spec-67-2-five-decks-retire-to-archive-presentations.md`
**Given** five decks under `presentations/` belong to no station (deckcraft, presenton-pixi-image, unity-data-stack, wasm-analytics-stack and six-quarter-roadmap), and herald's code, tests and docs read them by name
**When** every reader `git grep` finds is updated first and each deck moves to `archive/presentations/<slug>/` by `git mv` (CHAIN-STANDARD § 11)
**Then** `presentations/` holds none of the five, `git ls-files archive/presentations` lists each, and herald's suites pass
**And** no page, poster or test types the family's deck count
**Status:** done

### Story 67.3: The Design bridge retires with every consumer

As a maintainer of herald,
I want the Design bridge and everything that calls it out of the tree,
So that no command, test or page offers a Design round trip that has no far end after 2026-12-14.

**Type:** chore • **Effort:** L • **Deps:** S-67.2 • **FR/AD:** spec-pyforge-herald CAP-4, CAP-17, CAP-24, CAP-25, CAP-29, CAP-31, CAP-34, CAP-48, CAP-50 (retired 2026-11-28); CAP-1, CAP-30, CAP-36, CAP-51 (amended); FR-16.5 ← CAP-1, CAP-30; pyforge-herald:AD-1, AD-2 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/{cli.py,bridge.py,state.py,registry.py,watch.py,deck_pipeline.py,sync_all.py,errors.py,locking.py,db.py}`, `src/shared/packages/pyforge-herald/src/pyforge/herald/transport/**`, `src/shared/packages/pyforge-herald/tests/**`, `src/shared/packages/pyforge-herald/pyproject.toml`, `src/shared/packages/pyforge-herald/pixi.toml`, `src/shared/packages/pyforge-herald/scripts/export_web_snapshot.py`, `src/shared/packages/django-herald/**`, `presentations/*/README.md` (the `## Design project` sections), `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/glossary.md`, `.claude/skills/pyforge-herald/**`, `.claude/skills/bmad-agent-herald/**`, `docs/foundry/frames/stations/herald.frame.md`, `Containerfile`, `docs-site/src/content/dossier/dossier.yml`, `pixi.toml` (the `deck-sync-proof` task), `environment.yaml`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`, `docs/reference/station-cheat-sheet.md`, `docs/how-to/pixi-tasks.md`
**Spec:** `planning-artifacts/specs/spec-67-3-the-design-bridge-retires-with-every-consumer.md`
**Given** herald's `deck seed`, `pull`, `push`, `watch` and `status` verbs, `transport/`, `bridge.py`, the bridge state and the Design legs of `sync-all` drive standalone Claude Design, which closes on 2026-12-14
**When** each leaves the tree with every consumer herald owns: the parser and `contract.md`, the tests that drive them, the deck READMEs' `## Design project` sections and their parser, the portal's call, the skill and persona, the frame, the Containerfile line, the dossier and the `deck-sync-proof` task
**Then** `pixi run -e pyforge-herald pyforge-herald-test` and `pyforge-herald-live-test` exit 0, with `test_public_contract.py` holding a `contract.md` that lists none of the five verbs
**And** `read_potx_template` and the stamp code stay, the `mcp` dependency goes only if nothing still imports it (the lock moves by `pixi lock` only), and `environment.yaml` is regenerated by `estate reconcile`
**Status:** done

### Story 67.4: A currency check judges each deck's structural drift from a clean clone

As the operator, and doctor's advisory source,
I want one check that says whether each deck still matches the tree,
So that a stale deck is found the week it goes stale, and a count that moved is never mistaken for drift.

**Type:** feature • **Effort:** L • **Deps:** S-67.3, S-67.6 • **FR/AD:** spec-pyforge-herald CAP-66 (minted 2026-11-28); FR-16.3 ← CAP-66; pyforge-herald:AD-24
**Flag:** exempt: `detector-or-gate` (an advisory check that never gates a pull request; doctor judges it)
**Surface:** `scripts/deck_currency.py`, `tests/scripts/test_deck_currency.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/cli.py`, `src/shared/packages/pyforge-herald/tests/**`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`, `pixi.toml` (the `deck-currency` Guild task), `.claude/skills/pyforge-herald/**`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`
**Spec:** `planning-artifacts/specs/spec-67-4-a-currency-check-judges-each-deck-s-structural-drift-from-a-clean-clone.md`
**Given** no check can tell a deck that names a retired verb from one whose story count moved, and herald's CLI cannot run from a clean clone
**When** `scripts/deck_currency.py --root <path> [--json]` (standard library and PyYAML only) compares each deck's and herald docs page's citations, rosters and verb lists, retired capabilities, history markers and recorded input hashes against the tree and the structural facts, and `herald deck currency` wraps it
**Then** with `--json` it prints one report, a `verdict` of `current` or `drifted` and `findings` that each name a deck, a surface and a line, exits 0 on either verdict and 2 when it cannot run (a `--root` that is not a readable tree among the causes), and runs from a blobless clone
**And** a fixture whose only change is a story count stays `current`, and the wrapper takes `--json` and `-j` and exits in herald's declared domain (`contract.md`)
**Status:** done

### Story 67.5: The refresh run re-derives every deck from hashed inputs after a hand merge

As the operator on the laptop,
I want one run that merges artifact edits and re-derives only what changed,
So that a refresh is cheap, repeatable and never loses an edit someone made on a published artifact.

**Type:** feature • **Effort:** L • **Deps:** S-67.3, S-67.4, S-67.6 • **FR/AD:** spec-pyforge-herald CAP-66 (minted), CAP-9, CAP-21, CAP-22, CAP-32, CAP-33, CAP-36, CAP-55 (amended 2026-11-28); FR-16.4 ← CAP-66; pyforge-herald:AD-2, AD-3, AD-4 (amended)
**Flag:** `pyforge.herald.deck_refresh` (global; on in every environment from landing; fallback: `sync-all` re-derives every step on every run, as before; cleanup by 2027-02-26)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/{sync_all.py,stamps.py,deck_pipeline.py,cli.py}`, `src/shared/packages/pyforge-herald/tests/**`, `scripts/deck_export.py`, `scripts/deck_trio.py`, `scripts/deck_facts.py`, `presentations/*/published.json`, `presentations/_design-systems/*/fonts/**`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `docs/governance/flag-inventory/pyforge-herald.md`
**Spec:** `planning-artifacts/specs/spec-67-5-the-refresh-run-re-derives-every-deck-from-hashed-inputs-after-a-hand-merge.md`
**Given** `sync-all` re-derives every step on every run, stamps name a commit and an etag, and nothing records which artifact version was last published
**When** the run starts with the hand merge from `presentations/<slug>/published.json`, and `herald deck sync-all` re-derives facts, the Infographic Deck and the exports only where an input hash moved, with the pinned Playwright headless shell and the bundled fonts
**Then** a second run on unchanged inputs writes nothing, a pptx is re-exported only when its inputs changed, and each stamp names its input hash and tool versions
**And** publishing to claude.ai stays the operator's act, and a publish the artifact refuses over an unmerged edit stops the run
**Status:** done

### Story 67.6: Each deck's facts record its station's roster, verbs and capabilities by marker

As the currency check,
I want each deck's facts to carry the structural rows it judges,
So that drift in a roster, a verb list or a capability's state is found without running any station's CLI.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-15 (amended 2026-11-28), CAP-66; FR-16.6 ← CAP-15, CAP-66; pyforge-herald:AD-24
**Flag:** exempt: `detector-or-gate` (rows of the advisory `deck-facts` check that CAP-66's check reads)
**Surface:** `scripts/deck_facts.py`, `tests/scripts/test_deck_facts.py`, `presentations/pyforge-*/facts.yaml`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/facts-ledger.md`
**Spec:** `planning-artifacts/specs/spec-67-6-each-deck-s-facts-record-its-station-s-roster-verbs-and-capabilities-by-marker.md`
**Given** the fact ledgers hold counts and dates, `dream_log_<date>` rows tell dated history, and no row records a station's roster, verbs or capabilities by marker
**When** `deck-facts` derives `guild_stations`, the station's verb or duty list from its `--help` at the refresh, and the station Spec's capability counts by marker, and drops the `dream_log_<date>` rows
**Then** every station deck's `facts.yaml` carries those rows, and a date row never moves a verdict
**And** re-deriving on an unchanged tree reproduces each file byte-identically
**Status:** done

### Story 67.7: The standard states the present, tests hold it, and the Design-wrapped head retires

As a reader of any herald output,
I want the present-tense rule written down and held by tests,
So that a deck or page that tells history fails by name instead of waiting for a reader to notice.

**Type:** chore • **Effort:** L • **Deps:** S-67.2 (cross-station: marshal Story 132.1, same PR: `_PITCH_CHECK` stops requiring the head) • **FR/AD:** spec-pyforge-herald CAP-65 (minted 2026-11-28), CAP-8, CAP-14, CAP-20 (amended); FR-16.1 ← CAP-65; pyforge-herald:AD-3 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/infographic-standard.md`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/six-act-framework.md`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py`, `src/shared/packages/pyforge-herald/tests/**`, `scripts/deck_trio.py`, `tests/scripts/test_deck_trio.py`, `presentations/pyforge-*/project/* - Infographic.dc.html` and their `.stamp.json`, `presentations/pyforge-*/README.md`
**Spec:** `planning-artifacts/specs/spec-67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires.md`
**Given** the standard asks for a seed, programs shipped and a byte floor, no test refuses a Story id or a dated narrative, and `deck-trio` writes a Design-wrapped head nothing needs
**When** the standard takes content floors and the present-tense rule, `tests/unit/test_deck_history.py` checks every station deck surface and herald docs page, and the heads leave the tree
**Then** the tests fail by name on a Story, Epic or pull-request id, an unmarked date in running text, a seed, programs-shipped or receipts section, or a retired capability shown live, with the roadmap exempt
**And** a deck not yet refreshed is a strict `xfail` naming its Story (67.10–67.19), so the mark must leave when the deck is refreshed and none remains at the end
**Status:** done

### Story 67.8: The roadmap shows shipped capabilities by quarter and what is next, from repository data

As the operator and a newcomer to the fleet,
I want one roadmap that shows progression and plan from the repository,
So that the plan and what shipped are read from the ledgers and Specs, never typed.

**Type:** docs • **Effort:** L • **Deps:** S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65 (minted 2026-11-28); FR-16.2 ← CAP-65; pyforge-herald:AD-23
**Flag:** none (`spec-feature-flag-governance` Q1: documentation, counted at build from data the build already reads)
**Surface:** `scripts/docs_roadmap.py`, `docs/reference/roadmap.md`, `pixi.toml` (its `docs-roadmap` task), `docs-site/src/pages/status/**`, `docs-site/src/lib/status.ts`, `docs-site/scripts/verify_claims.py`, `docs-site/src/content/dossier/dossier.yml`, `docs-site/**` (the generated roadmap deck), `src/shared/packages/pyforge-herald/tests/**`
**Spec:** `planning-artifacts/specs/spec-67-8-the-roadmap-shows-shipped-capabilities-by-quarter-and-what-is-next-from-repository-data.md`
**Given** no page shows what shipped by quarter or what comes next, and the never-built six-quarter-roadmap deck was typed by hand
**When** `scripts/docs_roadmap.py` generates one docs page, `docs/reference/roadmap.md`: the capabilities shipped per quarter from each Spec's `(shipped <date>)` markers, beside now, next and blocked from the tracked ledgers and the `ready` capabilities; `/status/` and the dossier's campaign verbs show it, and a roadmap deck is generated from the same data
**Then** every figure is counted at build, and the history test exempts only this progression
**And** the page is registered in `docs/map.yaml` as `kind: generated` naming its generator (the row is spec-pyforge-doctor Story 74.2's), doctor's `docs-currency` passes on it (spec-pyforge-doctor:CAP-84), the dossier's `asserts:` still resolve true and `pages-check` passes
**Status:** done

### Story 67.9: Herald's docs pages state the present

As a reader of herald's docs,
I want herald's docs pages to say what the tree does today,
So that a how-to never sends a reader to a retired verb or a Design round trip.

**Type:** docs • **Effort:** M • **Deps:** S-67.3, S-67.4, S-67.5 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.3, FR-16.4 ← CAP-66; no AD moves; co-governed by spec-pyforge-doctor:CAP-84
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `docs/how-to/presentation-deck.md`, `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md`, `docs/how-to/run-herald-live-backend-locally.md`, `docs/how-to/record-progress-claims-and-notices-with-herald.md`, `docs/how-to/troubleshoot-herald-moments.md`, `docs/reference/herald-web-dashboard.md`, `docs/reference/herald-webhook-endpoint.md`, `docs/explanation/herald-four-moments.md`, `docs-site/README.md`
**Spec:** `planning-artifacts/specs/spec-67-9-herald-s-docs-pages-state-the-present.md`
**Given** herald's docs pages teach the Design seed and pull, name retired verbs and tell dated history, and `presentation-deck.md` round-trips decks through the `claude-design` MCP server
**When** each page is re-read against the tree and rewritten to the present, `presentation-deck.md` to the repository-first workflow (author in the repository, the refresh run, the check, the operator's publish)
**Then** `test_deck_history.py` passes for each page, doctor's `docs-currency` passes on the eight `docs/map.yaml` registers (spec-pyforge-doctor:CAP-84), and doctor's deck-currency source passes on `docs-site/README.md` (spec-pyforge-doctor:CAP-101)
**And** each page's `verified:` and `sources:` stamps name the files it was checked against
**Status:** done

### Story 67.10: The Atlas deck states the present

As anyone the deck is shown to,
I want the Atlas deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-atlas/**`
**Spec:** `planning-artifacts/specs/spec-67-10-the-atlas-deck-states-the-present.md`
**Given** the Atlas deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-atlas`, `deck-facts pyforge-atlas --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.11: The Doctor deck states the present

As anyone the deck is shown to,
I want the Doctor deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-doctor/**`
**Spec:** `planning-artifacts/specs/spec-67-11-the-doctor-deck-states-the-present.md`
**Given** the Doctor deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-doctor`, `deck-facts pyforge-doctor --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.12: The Genesis deck states the present

As anyone the deck is shown to,
I want the Genesis deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-genesis/**`
**Spec:** `planning-artifacts/specs/spec-67-12-the-genesis-deck-states-the-present.md`
**Given** the Genesis deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it says Mason has no station skill, where `.claude/skills/pyforge-mason/` is Mason's
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-genesis`, `deck-facts pyforge-genesis --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.13: The Herald deck states the present

As anyone the deck is shown to,
I want the Herald deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-herald/**`
**Spec:** `planning-artifacts/specs/spec-67-13-the-herald-deck-states-the-present.md`
**Given** the Herald deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it teaches the Design seed and pull, which retire with CAP-4
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-herald`, `deck-facts pyforge-herald --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.14: The Marshal deck states the present

As anyone the deck is shown to,
I want the Marshal deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-marshal/**`
**Spec:** `planning-artifacts/specs/spec-67-14-the-marshal-deck-states-the-present.md`
**Given** the Marshal deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-marshal`, `deck-facts pyforge-marshal --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.15: The Mason deck states the present

As anyone the deck is shown to,
I want the Mason deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-mason/**`
**Spec:** `planning-artifacts/specs/spec-67-15-the-mason-deck-states-the-present.md`
**Given** the Mason deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-mason`, `deck-facts pyforge-mason --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.16: The Scribe deck states the present

As anyone the deck is shown to,
I want the Scribe deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-scribe/**`
**Spec:** `planning-artifacts/specs/spec-67-16-the-scribe-deck-states-the-present.md`
**Given** the Scribe deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-scribe`, `deck-facts pyforge-scribe --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.17: The Steward deck states the present

As anyone the deck is shown to,
I want the Steward deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-steward/**`
**Spec:** `planning-artifacts/specs/spec-67-17-the-steward-deck-states-the-present.md`
**Given** the Steward deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it names four duties where `steward --help` lists 31
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-steward`, `deck-facts pyforge-steward --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.18: The Unifying Strategy deck states the present

As anyone the deck is shown to,
I want the Unifying Strategy deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-unifying-strategy/**`
**Spec:** `planning-artifacts/specs/spec-67-18-the-unifying-strategy-deck-states-the-present.md`
**Given** the Unifying Strategy deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, its Story deck says A is the copy source and then archived, where A is never archived
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-unifying-strategy`, `deck-facts pyforge-unifying-strategy --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.19: The Warden deck states the present

As anyone the deck is shown to,
I want the Warden deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7, S-67.1 • **FR/AD:** spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-warden/**`
**Spec:** `planning-artifacts/specs/spec-67-19-the-warden-deck-states-the-present.md`
**Given** the Warden deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it names the `--doctor` flag, renamed `--self-check`
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-warden`, `deck-facts pyforge-warden --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

### Story 67.20: The agentic-sdlc deck uses the fleet's current names

As a reader of the worked-example deck,
I want its station, verb and flag names to be today's,
So that the worked example never teaches a name the fleet no longer uses.

**Type:** docs • **Effort:** M • **Deps:** S-67.1, S-67.4 • **FR/AD:** spec-pyforge-herald CAP-65 (minted 2026-11-28); FR-16.1 ← CAP-65; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/agentic-sdlc/**`
**Spec:** `planning-artifacts/specs/spec-67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names.md`
**Given** the agentic-sdlc worked example names stations, verbs and flags by older names, which its `UPDATE-PLAN.md` lists
**When** a vocabulary pass applies the fleet's current names
**Then** `deck-currency` reports no dead command, flag or station name in the deck
**And** its narrative and slide count are unchanged
**Status:** done

## Currency reconciliation — 2026-11-28 (herald's outputs state the present and stay current)

*Chain-currency cascade (arch -> epics), CAP-65 and CAP-66 mint, Epic 67.* 2026-11-28: Epic 67 and Stories 67.1–67.20
are minted under `spec-pyforge-herald` CAP-65 and CAP-66 and the capabilities amended and retired the same day (FR-16.1..
FR-16.6; pyforge-herald:AD-1..AD-4 amended, AD-24 added). Every story is minted `backlog`. The keys `67-1-…` through
`67-20-…`, `epic-67` and `epic-67-retrospective` go through the Tier-3 feed and `sprint-ledger-sync`; 196 Story headings
map to 196 ledger keys.
**Content changed:** Epic 67, this section, `epicCount`, `storyCount` and `updated:`.

## Epic 68: The posters are published and a weekly check keeps watch (spec-pyforge-herald CAP-66, amended 2026-11-29)

Minted 2026-11-29 from the station Dream's entry of the same date on the operator's rulings of 2026-11-29: "complete remaining in one pr", "Posters only" and "Sun 20:00 Chicago". Epic 67 landed the repeatable loop (rxm7706/local-recipes#2457) and left the operator's publish and the weekly check undone; this epic does both on the operator's instruction.
**HARD boundaries:**
- The publish is the operator's act, carried out by the session on the operator's explicit instruction; each artifact is private on the operator's account and its sharing is the operator's.
- Nothing in the repository installs the routine: it is a cloud routine on the operator's account, and the repository records only what was published.

### Story 68.1: The posters are published and a weekly check keeps watch

As the operator,
I want the ten station posters published where people can view and comment on them, and a weekly check that says when a deck drifts,
So that the refreshed decks are seen, and the next refresh starts from a named drift instead of a reread.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-66 (realized, no text change); no FR or AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `presentations/<slug>/published.json` for the ten station decks, the station Dream, the Spec's `.memlog.md`, `epics.md`, the ledger (through the feed), the story spec
**Spec:** `planning-artifacts/specs/spec-68-1-the-posters-are-published-and-a-weekly-check-keeps-watch.md`
**Given** the ten station posters state the present and no deck carries a `published.json`
**When** each poster is published as a private Claude Artifact and recorded with `herald deck record-publish <slug> --artifact poster`, and a weekly cloud routine runs `scripts/deck_currency.py --root . --json` and republishes one private status artifact only when the verdict or the drifted decks change
**Then** every station deck's `published.json` names its poster's url and version id and passes `test_published_record_live.py`'s tracked-record check, and `herald deck hand-merge <slug>` lists the poster
**And** the routine's first run ends `unchanged` or `published` with the verdict
**Status:** done

## Epic 69: Every version of a deck's outputs stays reachable (spec-pyforge-herald CAP-67)

Minted 2026-11-29 from the station Dream's entry of the same date on the operator's rulings of 2026-11-29: "add to this pr itself", "Both" and "Approve the render", after the question how to view or download an older version of an infographic, deck or poster.
**HARD boundaries:**
- Git is the history. No older version is copied into the tracked tree; the History pages are Pages build output.
- A deck's current outputs still state the present (CAP-65); the history pages and the verb's listing are the only places a deck's past shows.
- Herald reaches git only through `pyforge.core.process` (the subprocess ratchet never grows).

### Story 69.1: herald deck history lists and writes every version of a deck's outputs

As the operator,
I want to list every version git holds of a deck's poster, deck, summary, Marp sources and exports, and to write one out,
So that I can view or download an older version without reading git's plumbing.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-67 (minted 2026-11-29); FR-16.7 ← CAP-67; no AD moves
**Flag:** `pyforge.herald.deck_history` (global; on in every environment from landing; fallback: the verb refuses with exit 2 and the History pages are not built; cleanup by 2027-02-27)
**Surface:** `src/shared/packages/pyforge-herald/src/pyforge/herald/{history.py,cli.py}`, `src/shared/packages/pyforge-herald/tests/**`, `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/contract.md`, the flag registration (`src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, the flag inventory)
**Spec:** `planning-artifacts/specs/spec-69-1-herald-deck-history-lists-and-writes-every-version-of-a-deck-s-outputs.md`
**Given** a deck whose outputs changed over several commits, renames included
**When** `herald deck history <slug> [--json]` runs, and `herald deck history <slug> --at <commit> --out <dir>` runs
**Then** the listing names every commit that changed each tracked output with its date and subject, and the written files equal `git show <commit>:<path>` byte for byte
**And** with the flag off the verb refuses with exit 2, and an unknown slug or commit is a usage error (exit 2)
**Status:** done

### Story 69.2: Each published infographic has a History page on the site

As a reader of the Pages site,
I want each infographic to link to its History, where every committed version of the poster renders and downloads,
So that I can open an older genesis infographic from the site itself.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-herald CAP-67 (minted 2026-11-29); FR-16.7 ← CAP-67; no AD moves
**Flag:** `pyforge.herald.deck_history` (the same switch as Story 69.1, read by the Pages build through the site's flag export)
**Surface:** the Pages build that publishes `herald/infographics/` (the docs-site generator and its tests), `.github/workflows/pages.yml` (full history for the build checkout), `docs/how-to/presentation-deck.md` (the section on older versions)
**Spec:** `planning-artifacts/specs/spec-69-2-each-published-infographic-has-a-history-page-on-the-site.md`
**Given** the gallery's infographics (`docs-site/src/content/site.yml` § include) and their posters' git history
**When** the Pages build runs with the flag on
**Then** it writes `herald/infographics/history/<slug>/index.html` listing every committed version of the poster, newest first, each with a rendered page and a download link, and each infographic page links to its History
**And** with the flag off no history page is built and no link appears; the how-to names the verb, the History pages and the Claude Artifact versions recorded in `published.json`
**Status:** done

## Epic 70: The deferral burn-down closes what is done and fixes what is small

Minted 2026-11-29 from the station Dream's entry of the same date, "the deferral burn-down closes what is done and fixes what is small", on the operator ruling of 2026-11-29 ("closures + all 327"). The triage of that date, ten read-only agents against main `29ed526669`, found 21 rows to close and 14 quick fixes for herald. Story-sized rows and ruling rows stay out of this epic. No capability text moves.

**HARD boundaries:**
- No capability text moves: every closure and every quick fix is under the CAP its row names, realized with no text change.
- A closure is confirmed in the file, line or commit its evidence names before the row moves. A claim that does not hold stays open.
- A quick fix stays about 30 lines and carries a test that fails before the change when the fix is code. A fix that needs a ruling, a governance file, a Spec text change or an outward act stays open.
- No flag: Story 70.1 is a chore and Story 70.2 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

### Story 70.1: the ledger closes the rows the burn-down found done

As an operator reading herald's deferred-work ledger,
I want the rows the burn-down found already fixed, obsolete or duplicate to say so,
So that the open list is only work that is still open.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each closed row (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-70-1-the-ledger-closes-the-rows-the-burn-down-found-done.md`
**Given** the triage lists 21 herald rows to close, and one of eight closures sampled across the fleet was wrong
**When** each row is confirmed in the file, line or commit its evidence names, and its status becomes `resolved` (already fixed) or `closed` (obsolete or duplicate) with one resolution line dated 2026-11-29
**Then** `deferred-work-check` exits 0, a row's `location:` is unchanged, and any row whose claim does not hold stays `open` and is named in the story spec's Spec Change Log
**Status:** done

### Story 70.2: the burn-down's quick fixes

As an operator clearing herald's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md`, `docs/how-to/`, `scripts/`, `src/shared/packages/pyforge-herald/tests/unit/`, `src/platform/tests/`, `src/shared/packages/django-herald/src/django_herald_portal/`, `src/shared/packages/pyforge-herald/src/pyforge/herald/`
**Spec:** `planning-artifacts/specs/spec-70-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 14 herald quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `herald`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done

## Epic 71: A stale bytecode directory does not fail the retired-transport test (spec-pyforge-herald CAP-4 and CAP-25, retired 2026-11-28; no capability text moves)

Minted 2026-12-03 from the station Dream's entry of the same date, "a stale bytecode directory does not fail the retired-transport test", on the operator ruling of the same day ("Yes, fix both"). The steward effort of that date found one herald test red on a long-lived checkout and green in CI. No capability text moves.

**HARD boundaries:**
- No capability text moves: the test proves CAP-4 and CAP-25's retirement ("`transport/` leaves the tree"), realized with no text change.
- Only the test changes. No production code, no package manifest, no governance file.
- The new test fails before the change and passes after it, and a transport module or package that is really present still fails the check.
- No flag: Story 71.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

### Story 71.1: the retired-transport test judges importable source, not leftover bytecode

As an operator running herald's suite on a long-lived checkout,
I want the test that proves herald ships no Claude Design transport to ignore a stale `__pycache__` directory,
So that a leftover directory cannot turn a retired capability's proof red.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** CAP-4 and CAP-25 (retired 2026-11-28, realized with no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py`
**Spec:** `planning-artifacts/specs/spec-71-1-the-retired-transport-test-judges-importable-source-not-leftover-bytecode.md`
**Given** a checkout holding an untracked `pyforge/herald/transport/` that contains only `__pycache__`, where `importlib.util.find_spec("pyforge.herald.transport")` returns a namespace spec
**When** `test_herald_has_no_design_transport_left_to_construct` asks for the importable source under that name instead of for a spec
**Then** the test passes there and in a clean checkout, and fails when a `transport` module or package with source is present
**And** two new tests, one with a bytecode-only directory and one with a real module and a real package, pin both directions
**Status:** done

## Epic 72: Herald's test builds stop repeating a build they already made (spec-pyforge-steward:CAP-175)

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's test builds stop repeating a build they already made", on the operator ruling of that day ("Yes, mint them"). A profile of `pyforge-herald-live-test` alone made 49 Astro builds of the docs site, 18 of them distinct, and the builds with the steps they run took about 1,050 of the run's 1,510 CPU-seconds.

**HARD boundaries:**
- A cached build is copied, never shared: each test reads its own copy, so no test reads another test's output.
- A build whose key cannot be computed builds as before; the Pages build does not change.
- No assertion is removed or weakened; no test is skipped or re-marked. No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 72.1: Herald's test builds copy a build already made from the same inputs

As the operator whose PR waits on herald's live half,
I want a test build whose inputs match a build already made in the run to copy that build instead of making it again,
So that herald's live half stops spending most of its CPU on repeated Astro builds.

**Type:** chore • **Effort:** M • **Deps:** herald 59.1, herald 61.1 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py` (the build cache beside `astro_build` and `build_site_dir`), `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py` (its own `_astro` call goes through the cache), `src/shared/packages/pyforge-herald/tests/conftest.py`, `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` (its `public/` reader holds on a hit), `src/shared/packages/pyforge-herald/tests/meta/test_build_cache.py` (new), `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-72-1-herald-s-test-builds-copy-a-build-already-made-from-the-same-inputs.md`
**Given** a profile of `pyforge-herald-live-test` alone on `52e5953e03`: 49 Astro builds, 18 distinct by their build variables and a digest of their inputs directory (one made 12 times, one 9 times, one 7 times), the builds taking 797 to 825 CPU-seconds and the steps they run 250 more, of the run's 1,510
**When** a test build's key — the child's environment less a named ignore list, each value keyed literally except the named path inputs (`HERALD_PAGES_REPO_ROOT`, `PAGES_BUILD_INPUTS_DIR`, the `NODE_OPTIONS` `--import` file), which are keyed by a digest of their contents and never by their per-test paths, its argv less the output path, and a digest of the build tree it reads less the `public/` and `build/` directories builds write, with the worker copy's root a placeholder throughout — matches a build already made in the run, in any module and any xdist worker
**Then** the build is copied from the cached output into the test's own output directory, the worker copy's `public/` and `build/` are restored as the build left them, the cached exit code and output are returned, and Astro does not run; the first build under a key holds a lock the others wait on; and a run with the docs-site install present makes no more builds than it has distinct keys, counted from the cache's log
**And** a build whose key cannot be computed builds as before, the cache lives one run (the controller's base temporary directory under xdist, the process's own otherwise), every test passes with the same assertions, and herald's live half takes less CPU than before, measured the same way
**Status:** done

## Epic 73: Herald's tests stop recompiling what node loads (spec-pyforge-steward:CAP-175)

Minted 2026-12-05 from the station Dream's entry of the same date, "herald's tests start node with a compile cache", on the operator ruling of that day ("Yes, mint both"). Steward Story 117.55's profile found `node` subprocesses using 268.1 of `pyforge-herald-live-test`'s 328.1 recorded CPU-seconds: 516 short module evaluations (109.9) and the Astro builds (about 158). Timed by hand, loading and type-stripping a module is most of a call's cost, and node's own compile cache cuts a `pages.mts` call from 0.183 to 0.083 CPU-seconds while each case keeps its own fresh process.

**HARD boundaries:**
- Each case still runs in a fresh node process; no module state is shared between cases.
- Each worker's cache lives one run; the Pages build, the docs-site modules and every call site's arguments do not change.
- No assertion is removed or weakened; no test is skipped or re-marked. No flag, and no capability text of `spec-pyforge-herald` moves.

### Story 73.1: Herald's tests start node with a compile cache

As the operator whose PR waits on herald's live half,
I want every node process herald's tests start to share one compile cache for the run,
So that herald's live half stops compiling the same docs-site modules and Astro code again in each process.

**Type:** chore • **Effort:** S • **Deps:** herald 72.1, steward 117.55 • **FR/AD:** spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/conftest.py` (the session fixture sets `NODE_COMPILE_CACHE`), `src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py` (`ENV_IGNORE` leaves it out of the build key), `src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py` (new), `src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py` (new; amended 2026-12-05)
**Spec:** `planning-artifacts/specs/spec-73-1-herald-s-tests-start-node-with-a-compile-cache.md`
**Given** 117.55's profile: 516 short `node --experimental-strip-types` calls (109.9 CPU-seconds, 453 of them through `ts()`) and the Astro builds (about 158) in `pyforge-herald-live-test`; and a hand timing of a `pages.mts` case at 0.183 CPU-seconds in a fresh process, 0.058 for a bare node start, 0.120 in a Worker and 0.083 in a fresh process with a warm `NODE_COMPILE_CACHE`
**When** herald's session fixture sets `NODE_COMPILE_CACHE` to a directory under each worker's own base temporary directory, removed when the session finishes, and Story 72.1's build-cache key leaves that variable out
**Then** every node child the tests start sees the cache, builds keep sharing their keys, and a whole-suite run with `HERALD_NODE_COMPILE_CACHE=0` gives every `ts()` result and test outcome the default run gives
**And** `pyforge-herald-live-test`'s median CPU, three runs each on main's files and the branch the same day, falls by at least 20 CPU-seconds (the low end of a 31 to 52 CPU-second estimate for the module calls, less each worker's cold compiles), and no median grows by more than 10% and 2 seconds
**And** (amended 2026-12-05 at the operator's ask, "so you are going to fix this next in 73.1") with `TMPDIR` unset on a machine whose `/tmp` shares no directory with the checkout, the built-site tests pass: the conftest moves such a session's `TMPDIR` to `~/.cache/pyforge-preflight-tmp`, so Astro's `isPathInRoot` no longer reads the install's real paths as relative to the copy's root
**Status:** done

## Epic 74: Herald's pages, facts and checks read the ticket tree (spec-pyforge-herald CAP-15, CAP-46, CAP-60, CAP-62, CAP-65 and CAP-66 amended; CAP-64 realized)

Minted 2026-12-06 from the station Dream's entry of the same date, "herald's part of the move to BMAD v7", on the operator's rulings (a) to (k) of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator rules the shape of the move to BMAD v7") and the Spec pass that gave `spec-pyforge-herald` CAP-15, CAP-46, CAP-60, CAP-62, CAP-65 and CAP-66 one dated clause each, registered as FR-17.1 to FR-17.4. No capability is minted. The operator's rulings (l) to (p) of the same day (the entry "The operator rules how the move's Stories are built, landed and judged") bind it too; they move no capability of herald's. The ruling the Epic rests on first is (a), "Full ticket tree"; the text the session wrote under that choice reads "The v7 container ticket becomes the Spec too. SPEC.md and memlogs are archived; the foundry seed and the nine Frames re-point. Closest to upstream, largest rewrite." After the move the planning store is one program, `program-pyforge`, with one initiative for each station (ruling (e)); the sprint ledger, `epics.md` and `SPEC.md` are gone; a build ends at `built` and marshal marks `done` (ruling (b)); and everything is converted, finished work included (ruling (g)).

Amended 2026-12-07 from the station Dream's entry of that date, "herald's part of the operator's answers on the move to BMAD v7", on the operator's rulings (s) to (bf) of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"). A ruling is the label the operator picked; where this Epic takes more than a label it says "this plan reads". The six capabilities are amended again, each in its clause of 2026-12-06, none is minted, and FR-17.1 to FR-17.4 are amended. What moves in this Epic: the store is one program with nine initiatives, where the paragraph above has one for each station, the ninth, `initiative-pyforge-guild`, holding the four governance Specs (rulings (ah), "Move into the store now", (ai), "A ninth initiative (Recommended)", and (bf), "Confirm all seven (Recommended)"); every capability id carries its Spec's prefix after the fold and its repair (rulings (aj), "v7.2 ids everywhere (Recommended)", and (be), "Prefix every Spec"); a story at `built` is counted apart and never as done (ruling (aw), "Its own count, never done (Recommended)"), and a story spec that read `superseded` and names no successor becomes `dropped` (ruling (af), "To `dropped` (Recommended)", as ruling (bm) of 2026-12-10 narrows it in the paragraph of that date below); every skill is a real folder under `.agents/skills/` (rulings (x), "Several harnesses", (aa), "All seven", and (bd), "One real tree for everything"); and Story 74.6 runs after the execution pull request has merged (ruling (av), "Own run after the merge (Recommended)"). In this Epic's text a capability is still cited in today's form, since the store is v6 until the move converts it.

Amended 2026-12-10, three times. First on operator ruling 2026-12-10 (bi), "You republish all ten after 74.6 (Recommended)": the operator republishes the ten posters after Story 74.6. Then on the independent review of this planning change and operator ruling 2026-12-10 (bl), "Prefixed REQ ids (Recommended)": a requirement line that a conversion derives from a PRD takes a prefixed `REQ` id, where this Epic's text of 2026-12-07 had it keep `R<n> (FR-<n>)`, which was the session's reading and no ruling. The boundary on ids below and Stories 74.1 and 74.3 follow, and Story 74.6's And clause marks what it takes from the text under (bi). Last on operator ruling 2026-12-10 (bm), "Successor's status (Recommended)", which narrows (af): a story whose superseded story spec names a successor takes the successor's status, and only a superseded story spec with no successor becomes `dropped`. The Story numbers and the count under the label are the choice's text, the session's, read again on the tree that day (the fact list below). So the count exception of 2026-12-07 covers one story, steward 87.2, and atlas 10.5 and mason 5.4 move no figure. The boundary on counts below and Stories 74.2 and 74.3 follow. No capability is minted and no Story is added.

Where the move starts for herald, read at `b346fe314a` on 2026-12-06:

- No module of `pyforge.herald` reads the planning store. In the package, 11 files name `planning-artifacts`, 5 `sprint-status`, 2 `epics.md` and 2 `SPEC.md`: tests and fixtures, two READMEs, the package `pixi.toml` and one dated comment.
- Four scripts herald's Spec governs read the store by paths they build themselves: `scripts/docs_roadmap.py`, `scripts/deck_facts.py`, `scripts/deck_currency.py` and `docs-site/scripts/verify_claims.py`. Each imports only the standard library and PyYAML, with its sibling scripts. The roadmap generator and the measurer run in the `site` environment, and the currency check in a blobless clone.
- The ten `presentations/pyforge-*/facts.yaml` hold 248 `source` expressions that read the store: 196 a sprint ledger, 42 a `SPEC.md`, 10 the companion `facts-ledger.md`.
- The fleet board reads `fleet-status.json`, which steward writes, and knows no `built`.
- The dossier names a retired artifact on 11 lines, 91 tracked text files under `presentations/` on 489 lines, and herald's docs pages on 19.
- `contract.md` and ten other companions sit beside `SPEC.md`, read by path from a test, two scripts, the compiled skill and the deck how-to.

And what the rulings of 2026-12-07 touch, read at `0c3827120e` on 2026-12-07:

- `scripts/docs_roadmap.py` reads the four governance Specs by a path it builds, `docs/governance/spec-*/SPEC.md` (lines 61 and 97), and `tests/meta/test_roadmap.py` builds a fixture on that path.
- A capability id is read in four places. `scripts/docs_roadmap.py`, `scripts/deck_facts.py` and `scripts/deck_currency.py` each read a definition line that begins `CAP-` or `HER-`. `scripts/deck_currency.py` reads a citation only where no hyphen stands before `CAP-`. `tests/meta/test_public_contract.py` reads `CAP-n` and `spec-<slug>:CAP-n`; `cli.py` cites a capability on 17 lines and `contract.md` on 30. Each `facts.yaml` states its `spec_capabilities` range as `CAP-1..<n>`.
- `.claude/skills/` is named by three of herald's test files on 24 lines, by herald's `marshal-policy.toml` on 2 (lines 254 and 440), by `scripts/deck_facts.py` on 1 (line 597) and its test on 1, by each of the ten `facts.yaml` on 1, by the persona's `SKILL.md` on 5 and its `customize.toml` on 1, and by 22 tracked files under `presentations/`. Herald's Spec names no `.claude/skills/` path in its `surface:`.
- Three story specs read `superseded`: atlas 10.5 and mason 5.4, whose ledger rows read `done`, and steward 87.2, whose row reads `blocked`. Read again at `fa72cc0854` on 2026-12-10: atlas 10.5 and mason 5.4 each name a successor (`superseded_by:`) whose status is `done`, and steward 87.2 names none.
- On four lines the dossier gives the foundry seed, or what a Frame names, as a Dream and its memlog.

Not herald's, and not planned here: `scripts/fleet_scan.py` (marshal's Spec governs it; `deck_facts.py` imports one function of it), `scripts/docs_station_verify.py` (doctor's), and `sprint-ledger-query`, `scripts/pages_fleet_status.py` and `.github/workflows/pages.yml` (steward's). `scripts/deck_export.py` and `scripts/deck_trio.py` read no planning store. Since 2026-12-07 also not herald's: `.github/workflows/pyforge-station-tests.yml`, whose live-path arrays name `.claude/skills` (steward's lane re-points every workflow filter); the prefixes and the place they are kept (steward Story 164.4); the rewrite of live capability citations across the estate (steward Story 165.13); the move of the skills themselves (steward Story 164.9); and the fold of the four governance Specs (steward Story 164.10).

Every Story is minted `blocked` and no story spec is minted yet (the precedent is steward's Epic 159). The Stories are held for the v7 execution branch: ruling (d) lands the move as a planning pull request and then one execution pull request. The operator releases each Story, and an agent never flips the key. A dependency on another station's Story is written `<station>:S-<epic>.<story>`. Each Story is built attended on that branch (ruling (m), "Attended on the branch (Recommended)"), by the procedure steward Story 164.8 states: in its own worktree cut from the integration branch, by one session, reviewed by a separate session, and merged into the branch on the operator's release of that Story. Every Story here already waits on a Story that waits on steward Story 164.8, so none names it directly. Since operator ruling 2026-12-07 (av), "Own run after the merge (Recommended)", Story 74.6 is the exception: it is not built on the branch. It is held until the execution pull request has merged and the operator releases it, and it is then built on `main` as a refresh run of its own.

**HARD boundaries:**
- Herald names the planning store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, the resolver and reader of marshal Story 139.1. That Story's guard reads only Python files under `src/shared/packages/*/src/`, `scripts/` and `.claude/hooks/`, tests excluded: it holds `scripts/docs_roadmap.py`, `scripts/deck_facts.py` and `scripts/deck_currency.py`, and not `docs-site/scripts/verify_claims.py`, the board's TypeScript and Astro files, herald's tests, `tests/scripts/` or a fixture. Those are held by herald's own check, a test in herald's suite that Story 74.1 adds (`tests/meta/test_no_store_path_literals.py`) and Stories 74.2 to 74.4 extend to the files each changes: it fails, naming the file and line, when one of its listed files names the program folder, an initiative folder's prefix or the tickets script's path outside its own pins.
- The four scripts keep needing nothing installed beyond the standard library and PyYAML. The `site` environment gains no pyforge dependency (CAP-60), and the currency check still runs from a blobless clone (CAP-66, herald:AD-24). So each script loads the two store modules from the tree it reads. A Story stops and asks if those modules need more than the standard library, or if reading a plan's status needs a tool those places lack.
- A count the conversion must not move equals its v6 value at the conversion's parent commit: stories and epics by status, capabilities by marker, capabilities shipped in a closed quarter. The Story that re-points a reader records both values. One exception since ruling (af), "To `dropped` (Recommended)", as operator ruling 2026-12-10 (bm), "Successor's status (Recommended)", narrows it: a story whose story spec read `superseded` at that commit and names no successor converts to `dropped`, and this plan reads the label of (af) as taking it out of each figure that held it. One exists on 2026-12-10 (steward 87.2, ledger row `blocked`). A story whose superseded story spec names a successor takes the successor's status and is no exception: two exist on that day (atlas 10.5 and mason 5.4, each with a successor at `done` over a ledger row `done`), and they move no figure. The Story numbers and the count are the choice's text, the session's, read again on the tree that day; the Story counts them again and names each in its evidence.
- A story at `built` is counted in a count of its own on the fleet board, in the dossier and on the roadmap, and nowhere as done (ruling (aw), "Its own count, never done (Recommended)"). A story at `dropped` is in no figure. The ruling's question named those three places; a deck shows done over total, where a `built` story is in the total and never in the done figure, and no deck fact is added for it.
- A figure over the fleet is taken over every initiative the program holds, nine with `initiative-pyforge-guild`; a station's figure is its own initiative's; and a count of stations stays the roster's. A Story stops and asks if the resolver of marshal Story 139.1 does not address the ninth initiative.
- The capability markers and their dates must survive the fold. The rehearsal's fold dropped them; steward Story 164.4 decides where they live. Stories 74.1, 74.3 and 74.4 stop and ask if they cannot be read.
- Since ruling (be), "Prefix every Spec", a capability's id carries its Spec's prefix after the fold and its repair, and a requirement line that a conversion derives from a PRD is no capability: by operator ruling 2026-12-10 (bl), "Prefixed REQ ids (Recommended)", it takes a prefixed `REQ` id (the form `<PREFIX>-REQ-<n>`, the `(FR-<n>)` kept as provenance, and the fallback to `R<n>` where steward Story 164.4 finds that v7's scripts refuse that form are the choice's text, the session's), so a reader of herald's tells a capability by the `CAP` in its id and not by its prefix alone. The prefixes are the plan's proposal until the operator reviews them, and their one home is steward Story 164.4: a Story here reads them from that home as data and holds no copy. Each of herald's readers of an id reads the prefixed form and, until steward Story 165.13 has rewritten the citations that reader reads, today's forms too, so that neither order of landing breaks a suite.
- Herald names a skill by its path under `.agents/skills/`, the one real tree (ruling (bd)). Git matches no path below a link, so a filter of herald's names the real tree; a direct path through a link still opens the file, and herald re-points those readers too. Herald changes no workflow.
- After the fold, drift on a file herald's Spec governs is reconciled by a `Surface reconcile` line on the `.memlog.md` of herald's initiative ticket and a scoped stamp (ruling (ak), "Line on the initiative memlog (Recommended)"), as doctor's Epic 83 leaves the stamp.
- Herald's outputs still state the present and name no Story, Epic or pull-request id (CAP-65). The currency check stays advisory, and doctor, not herald, judges it.
- Herald plans no detector and changes no file another station's Spec governs.
- A generated page is regenerated by its generator, in the Story that changes the generator, and never by hand. Publishing to claude.ai stays the operator's act. Since ruling (av) no Story the merge waits on (74.1 to 74.5) rewrites a deck's prose or a derived file of a deck: that is Story 74.6's, after the merge.
- A capability clause tagged `(unbuilt; Story 74.n)` loses its tag when that Story lands, in the text the fold leaves, through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (ruling (n), "Through bmad-agent-po (Recommended)").
- No BMAD v7 install, `bmad setup` or migration is run by a herald Story. No flag: ruling (d) lands the move in one pull request, so nothing of it reaches `main` half-built. Story 74.6 lands after that pull request (ruling (av)) and is documentation, which needs no flag.
- Epic 74's number is re-checked against origin/main's highest herald Epic before this block merges and before each merge of main into its branch; renumber only the lines the branch added. While the execution branch is open, no herald Epic, Story, Spec or ledger change lands on `main` (ruling (o), "Freeze planning on main (Recommended)"): a planning need found meanwhile queues as a deferral and is minted on the branch.
- One bar (ruling (p), "One bar (Recommended)"): a Story here is done when herald's own suites pass (`pyforge-herald-test` and its live half) and its evidence names each other lane that may still be red, with the unlanded Story that makes it red. No Story here requires full `detectors-ci` or full `pr-preflight` exit 0; that is steward Story 165.9's alone. Where an AC runs another station's check on herald's own files (doctor's documentation currency or its deck-currency source), it runs the check as that station's Story leaves it. That bar is the branch's, so it holds Stories 74.1 to 74.5. Story 74.6 runs on `main` after the merge (ruling (av)), and this plan reads main's ordinary merge bar as judging it: a local `detectors-ci` exit 0, through the full `pr-preflight`.
- The guard of steward Story 165.4 starts from a baseline grouped by lane. Each Story here that re-points a file in herald's group removes that file's row once the guard has landed. Story 74.5, herald's last Story that steward Story 165.9 waits on, waits on Story 165.4 and leaves herald's group empty but for rows of files Story 74.6 rewrites, each with that reason; Story 74.6 removes those. Since ruling (bd) the guard also names the literal `.claude/skills/` (steward's lane adds it), so herald's group holds those rows too. Since ruling (av) the rows Story 74.6 owns merge to `main` with the execution pull request and go when that Story lands.
- Only the operator flips a `blocked` key. No hand edit of `SPEC.md` or `sprint-status-ledger.yaml` while they exist, and none of a container ticket's requirement or invariant lines after the conversion (ruling (n)).

### Story 74.1: the roadmap is counted from the ticket tree

As a reader of the roadmap page and the site's status pages,
I want the roadmap counted from the store the estate runs on,
So that what shipped, what is next and what is blocked are the ticket tree's, and not an archive's.

**Type:** chore • **Effort:** M • **Deps:** marshal:S-139.1, steward:S-164.3, steward:S-164.4, steward:S-164.10 (the four governance Specs become the ninth initiative) • **FR/AD:** spec-pyforge-herald CAP-65 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-17.1; herald:AD-23 holds; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/docs_roadmap.py`, `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py`, `docs-site/src/loaders/roadmap-loader.ts`, `docs-site/src/lib/status.ts`, `docs-site/src/pages/status/roadmap/[...index].astro` and `docs-site/src/content.config.ts` (the list of `built` stories, where the emitted data gains it), `docs/reference/roadmap.md` (regenerated by `docs-roadmap`), `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` (new)
**Given** `scripts/docs_roadmap.py` reads, for each roster station, every `planning-artifacts/specs/spec-*/SPEC.md` for capability definition lines and their first marker, `sprint-status-ledger.yaml` by epic, the Epic headings of `epics.md` and `deferred-work-ledger.md`, and the four Guild Specs under `docs/governance/`; it counts a story as started at `ready-for-dev`, `in-progress` or `review`; the site's loader runs it with `--emit` in the `site` environment, which carries PyYAML and no `pyforge-core`; `test_roadmap.py` builds its fixture from those four file names; the rehearsal's fold dropped the capability handles and the ship dates; the generator builds the Guild Specs' path itself (`docs/governance/spec-*/SPEC.md`, lines 61 and 97) and the page says its `governance` row counts the Specs under `docs/governance/`; and it reads a capability's id from a definition line that begins `CAP-` or `HER-` and tells two Specs of one station apart by their names
**When** the generator reads each initiative's capabilities, with the markers and dates steward Story 164.4 leaves them, the plan statuses by epic, the epic titles and the deferred-work ledger through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded from the tree it reads; counts a story as started at `ready-for-dev`, `in-progress` or `in-review`; lists the stories at `built` under a heading of their own, with their count, and counts none as started or done (ruling (aw), "Its own count, never done (Recommended)"; this plan reads the label as a count of its own on the roadmap too, where the text of 2026-12-06 had `built` started); lists an epic under now or next only while a story of it is neither done, blocked, built nor dropped, under now when one of those stories is started, when a story of it is already `built` or `done`, or when the epic itself is in progress, and under next otherwise; shows no `dropped` story; reads the four governance Specs from `initiative-pyforge-guild`, the ninth initiative, where steward Story 164.10 folds them (rulings (ah), (ai) and (bf)), and names no path under `docs/governance/` for a Spec; prints each capability's prefixed id (ruling (be), "Prefix every Spec") and tells the Specs of one initiative apart by prefix, learning which Spec a prefix names from the place steward Story 164.4 keeps the prefixes, read as data; and counts as a capability no requirement line that a conversion derived from a PRD, which takes a prefixed `REQ` id (ruling (bl), "Prefixed REQ ids (Recommended)") or, where steward Story 164.4 falls back to it, keeps `R<n>`
**Then** `tests/meta/test_roadmap.py` exits 0, and fails by name when the generator holds a string constant that names `SPEC.md`, `sprint-status-ledger.yaml`, `epics.md`, `planning-artifacts` or `docs/governance/spec-`, when a fixture ticket tree's shipped-by-quarter, ready, now, next, built and blocked figures differ from its tickets, when a `built` story is counted as started or done, when a capability of a Spec in a fixture ninth initiative is missing from the counts, and when a requirement line that a conversion derived from a PRD, with its prefixed `REQ` id or, where steward Story 164.4 falls back to it, its `R<n>`, is counted as a capability, each of the four new cases shown red first; on the converted store the shipped-by-quarter counts of every closed quarter, the four governance Specs' among them, and the count of `ready` capabilities, equal those the generator gave on the v6 store at the conversion's parent commit, and the Story's evidence records both; and `python scripts/docs_roadmap.py --check` exits 0 after one regenerate
**And** `pixi run -e site pages-check` exits 0 with the roadmap pages rendered; the generator still imports nothing the `site` environment lacks; the guard of marshal Story 139.1 finds no store path literal in the generator; herald's own check, `tests/meta/test_no_store_path_literals.py`, lists the generator, `test_roadmap.py` and its fixture, `roadmap-loader.ts` and `status.ts`, exits 0 on them and exits 1, naming the file and line, on a `program-pyforge`, `initiative-pyforge-` or `method/scripts/tickets.py` literal planted in the test and in the TypeScript file, shown red first on each; the regenerated page is committed as generated pages are, its body and then one clean restamp; the page's sentence on what its `governance` row counts says the four Specs are read from the ninth initiative, and the row keeps its name and its counts; the site's roadmap page shows the list of `built` stories and `pages-check` still exits 0 on an input that carries none; and the Story stops and asks if a capability's marker or date cannot be read after the fold, if the prefixes cannot be read as data with the standard library and PyYAML in the `site` environment, or if the resolver of marshal Story 139.1 does not address the ninth initiative
**Status:** backlog (released by the operator on 2026-12-11; Story 74.1 also waits on marshal Story 139.1 and steward Stories 164.3, 164.4 and 164.10)

### Story 74.2: the dossier's figures and the fleet board count the ticket tree's statuses

As a reader of the dossier and the fleet board,
I want each station's story figures counted from the plans' own statuses,
So that a story a build has finished and marshal has not accepted is never shown as done.

**Type:** chore • **Effort:** M • **Deps:** S-74.1 (herald's own check), marshal:S-139.1, marshal:S-139.2, marshal:S-139.11, steward:S-164.3, steward:S-165.11 (writes the `built` count into `fleet-status.json`) • **FR/AD:** spec-pyforge-herald CAP-46 and CAP-60 (each amended 2026-12-06 and 2026-12-07; the clauses tagged for this Story); FR-17.2; herald:AD-23 holds; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs-site/scripts/verify_claims.py`, `docs-site/src/lib/status.ts`, `docs-site/src/pages/status/[...index].astro`, `docs-site/src/content/dossier/dossier.yml` (the `stories_built` figure of each station band; no prose), `src/shared/packages/pyforge-herald/tests/unit/test_verify_claims_emit.py`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` and `src/shared/packages/pyforge-herald/tests/meta/test_one_generator.py` (where each pins a band's check keys), `src/shared/packages/pyforge-herald/tests/meta/test_dossier_cutover_claims.py`, `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py`, `src/shared/packages/pyforge-herald/tests/unit/test_status_pages_flag_states.py`, `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` (its file list)
**Given** `verify_claims.py` counts `stories_epics` and `stories_open` from `planning-artifacts/sprint-status-ledger.yaml` under each station's project, at build, in the `site` environment; `stories_open` is every story that is neither `done` nor `blocked`, over the blocked ones; `status.ts` reads `fleet-status.json`, which steward's `sprint-ledger-query` and `scripts/pages_fleet_status.py` write, counts `epics`, `in_progress`, `backlog` and `blocked` beside done over total, and lists the `blocked` and `backlog` keys for attention; three test files build a ledger fixture by path; after the move a plan's status may read `built` or `dropped`, the one status table being marshal's (Story 139.11); and steward Story 165.11 makes `scripts/pages_fleet_status.py` write each station's `built` count into `fleet-status.json`
**When** the measurer counts from the plan statuses of each station's initiative through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded from the tree it measures; a story at `built` is counted in a figure of its own, the check key `stories_built`, which each station's band shows beside `stories_open`, and is neither done nor open (ruling (aw), "Its own count, never done (Recommended)"; this plan reads the label as a count of its own in the dossier too, where the text of 2026-12-06 had a `built` story open); a `dropped` story is in no figure (ruling (af), "To `dropped` (Recommended)"), and an entry with no plan is open; a closed epic is one the reader reports closed; a station's figures are its own initiative's, the hero's fleet figure is summed over every initiative the program holds, nine with `initiative-pyforge-guild` (rulings (ai) and (bf)), and the hero's count of stations stays the count of station sections; the board shows a station's `built` count, read from the key steward Story 165.11 writes, in a count of its own, as built and not yet accepted, and never as done; it counts a `dropped` story in no bar; and it shows one row for each entry its input holds and fixes no count of rows
**Then** `tests/unit/test_verify_claims_emit.py` exits 0, and fails when `stories_epics` counts a `built` or `dropped` story as done, when `stories_open` counts a `built` or a `dropped` story, when `stories_built` differs from the fixture's count of stories at `built`, when the hero's fleet figure leaves out a story planted in a ninth initiative, or when a station section whose initiative is missing does not exit 2 naming the section, the three new cases shown red first; on the converted store every station's `stories_epics` equals the figure the v6 ledger gave at the conversion's parent commit, but for a story whose story spec read `superseded` there and names no successor, which converts to `dropped` and leaves the figure that held it (on 2026-12-10 one, steward 87.2, ledger row `blocked`, which leaves steward's blocked figure and no `stories_epics` figure), while a story whose superseded story spec names a successor takes the successor's status (operator ruling 2026-12-10 (bm), "Successor's status (Recommended)"; on 2026-12-10 atlas 10.5 and mason 5.4, each with a successor at `done` over a ledger row `done`, so neither moves a figure), and the Story's evidence records both values and names each such story of either kind; on a fixture `fleet-status.json` whose stations carry a `built` count, the board shows it, the bar's width stays done over total, floored, and the attention block lists no `built` or `dropped` key; on a fixture of nine entries, one of them with no story, the board shows nine rows and the empty row's bar has width 0; and `pixi run -e site pages-check` exits 0 on an input that carries no `built` key
**And** the envelope of `fleet-status.json` keeps its required keys, and the board reads the input steward Story 165.11 writes without importing any of steward's code; the `site` environment gains no dependency; herald's own check of Story 74.1 lists `verify_claims.py`, `status.ts`, the status page and the four test files above, exits 0 on them and exits 1, naming the file and line, on a store path literal planted in the measurer and in a test, shown red first on each (the guard of marshal Story 139.1 does not read these files); each of the dossier's eight station bands gains the `stories_built` figure, a band that lacks it fails a test of herald's suite, and no prose of the dossier moves in this Story (that is Story 74.6's); whether the board's input carries an entry for the ninth initiative is its writer's, steward's, and the board asks nothing of it; and the Story stops and asks if the two store modules cannot be loaded in the `site` environment, or if the reader of marshal Story 139.1 does not list the initiatives the program holds
**Status:** backlog (released by the operator on 2026-12-11; Story 74.2 also waits on Story 74.1, marshal Stories 139.1, 139.2 and 139.11 and steward Stories 164.3 and 165.11)

### Story 74.3: deck facts are derived from the ticket tree

As an author who refreshes a deck,
I want every count a poster shows derived from the store the estate runs on,
So that a fact's `source` names a file that exists and a value the tree holds.

**Type:** chore • **Effort:** L • **Deps:** S-74.1 (herald's own check), marshal:S-139.1, steward:S-164.3, steward:S-164.4, steward:S-164.9 (every skill is a real folder under `.agents/skills/`) • **FR/AD:** spec-pyforge-herald CAP-15 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); CAP-18, CAP-19 and CAP-21 hold with no text change; FR-17.3; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/deck_facts.py`, `tests/scripts/test_deck_facts.py`, the ten `presentations/pyforge-*/facts.yaml` (re-derived by `deck-facts`), and the marked surfaces `deck-facts --refresh` rewrites, `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` (its file list)
**Given** `deck_facts.py` derives each station's story and epic counts from `_bmad-output/projects/pyforge-<station>/planning-artifacts/sprint-status-ledger.yaml`, read through `parse_sprint_status` of `scripts/fleet_scan.py` (marshal's Spec governs that file), and its Spec status and capability counts by marker from `specs/spec-<slug>/SPEC.md`; the ten station ledgers hold 248 `source` expressions that name those paths (196 a sprint ledger, 42 a `SPEC.md`, 10 `facts-ledger.md`); each ledger's header names the companion `facts-ledger.md` by its path in the Spec folder; a re-derive on an unchanged tree reproduces each file byte for byte; the deriver reads the conda-forge-expert skill's version from `.claude/skills/conda-forge-expert/SKILL.md` (line 597), which each of the ten ledgers names as a `source`; and it reads a capability's id from a definition line that begins `CAP-` or `HER-` and states each `spec_capabilities` range as `CAP-1..<n>`
**When** the deriver reads the plan statuses and the capabilities of each initiative through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded from the tree it reads, with the markers steward Story 164.4 leaves; each row's `source` names what was read; the header names the companion where the conversion carried it; a capability is the requirement line the fold and its repair leave, its id carrying its Spec's prefix (ruling (be), "Prefix every Spec"), so each `spec_capabilities` row states its range in the prefixed form and no requirement line that a conversion derived from a PRD is counted, whether it carries a prefixed `REQ` id (ruling (bl), "Prefixed REQ ids (Recommended)") or, where steward Story 164.4 falls back to it, `R<n>`; a story at `built` is in the total and never in a done figure, and a story at `dropped` is in neither (rulings (aw) and (af)); a fleet total is summed over every initiative the program holds; the skill's version is read from `.agents/skills/conda-forge-expert/SKILL.md`, the real tree (ruling (bd), "One real tree for everything"); and the ten ledgers are re-derived once with `deck-facts <slug> --refresh`
**Then** `pixi run -e pyforge-guild pytest tests/scripts/test_deck_facts.py -q` exits 0, and fails by name when a `facts.yaml` row's `source` names `sprint-status-ledger.yaml`, a `SPEC.md`, a path under `planning-artifacts/` or a path under `.claude/skills/`, when a requirement line that a conversion derived from a PRD, with its prefixed `REQ` id or, where steward Story 164.4 falls back to it, its `R<n>`, is counted as a capability, when a `built` or `dropped` story is counted as done, and when the counts derived from a fixture ticket tree differ from that fixture's plan statuses; every story, epic and capability count of the ten re-derived ledgers equals the same derivation on the v6 store at the conversion's parent commit, and the Story's evidence lists any that differ with its cause, the one known on 2026-12-10 being steward 87.2, whose story spec read `superseded` and names no successor, so that it converts to `dropped` and leaves each figure that held it, while atlas 10.5 and mason 5.4, whose superseded story specs each name a successor at `done`, keep `done` and differ in no count (operator ruling 2026-12-10 (bm), "Successor's status (Recommended)"); and a second `--refresh` on unchanged inputs rewrites no file
**And** the deriver imports no `fleet_scan` function that reads a v6 file, and nothing beyond the standard library, PyYAML and the two store modules; the guard of marshal Story 139.1 finds no store path literal in it; herald's own check of Story 74.1 lists `tests/scripts/test_deck_facts.py`, its fixture and the ten `facts.yaml`, exits 0 on them and exits 1, naming the file and line, on a store path literal planted in the test, shown red first; `deck-facts <slug> --check` reports 0 `mismatch` on each of the ten decks after the refresh; no deck's prose is rewritten by this Story, and where a poster shows a capability range in today's form the Story lists the line for Story 74.6 and stops and asks if `--check` cannot pass without rewriting it; and the Story stops and asks if a capability's marker cannot be read after the fold, or if the prefixes cannot be read as data with the standard library and PyYAML
**Status:** backlog (released by the operator on 2026-12-11; Story 74.3 also waits on Story 74.1, marshal Story 139.1 and steward Stories 164.3, 164.4 and 164.9)

### Story 74.4: the currency check judges decks against the ticket tree

As the operator whose weekly routine runs the currency check from a clean clone,
I want the check to find each station's retired capabilities, contract and statuses where the conversion left them,
So that a `current` verdict is about the tree the estate runs on, and the check still runs where the routine runs.

**Type:** chore • **Effort:** M • **Deps:** S-74.3, marshal:S-139.1, steward:S-164.3, steward:S-164.4, steward:S-164.10 (the four governance Specs become the ninth initiative) • **FR/AD:** spec-pyforge-herald CAP-66 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-17.3; herald:AD-24 is amended by this Story (the check also loads the two store modules from the tree it judges, and reads the prefixes as data)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/deck_currency.py`, `tests/scripts/test_deck_currency.py`, `src/shared/packages/pyforge-herald/src/pyforge/herald/currency.py` (only if the wrapper's argv moves), `_bmad-output/projects/pyforge-herald/planning-artifacts/architecture/architecture-pyforge-herald-2026-08-01/ARCHITECTURE-SPINE.md` (AD-24, where the conversion carries the spine), `src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py` (its file list)
**Given** `deck_currency.py` builds four paths itself: `_bmad-output/projects/*/planning-artifacts/specs/<spec>/SPEC.md` for a station's retired capabilities, each station's `contract.md` and the core contract in a Spec folder, and each station's `sprint-status-ledger.yaml`; herald:AD-24 and CAP-66 say it imports only the standard library and PyYAML and runs from a blobless clone; `tests/scripts/test_deck_currency.py` fails by name on any other import; doctor's source runs the script with `--root`; a deck or a herald docs page that cites a path under `planning-artifacts/` cites a path the conversion moves; the check's pattern for a cited capability reads `CAP-n` and `spec-<slug>:CAP-n` and refuses an id that a hyphen precedes, so it would read no prefixed citation and a deck that showed a retired capability live under its prefixed id would pass unseen; and it finds a named Spec only under a station's project, so a cited capability of one of the four governance Specs is not judged today
**When** the check reads those four through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded by path from the tree `--root` names; the import test admits those two modules and nothing else new; herald:AD-24 gains that clause; the check reads a cited capability in its prefixed form (ruling (be), "Prefix every Spec") and judges it against the Spec its prefix names, in whichever of the nine initiatives holds that Spec (rulings (ai) and (bf)); it learns which Spec a prefix names from the place steward Story 164.4 keeps the prefixes, read as data from the judged tree; and it still reads a bare `CAP-n` as the deck's own station's, since a line no refresh has reached keeps today's form
**Then** `pixi run -e pyforge-guild pytest tests/scripts/test_deck_currency.py -q` exits 0, still fails by name when the script imports a module outside the standard library, PyYAML and the two store modules, and fails when a fixture deck on a fixture ticket tree that shows a retired capability live, or cites a flag its station's carried `contract.md` does not name, or cites a path under `planning-artifacts/`, is not reported `drifted` with that finding, and when a fixture deck that shows a retired capability live under its prefixed id, its own station's or a Spec's of a fixture ninth initiative, is not reported `drifted` with the `retired-cap` finding, shown red first on today's pattern; `python scripts/deck_currency.py --root <clone> --json` in a fresh blobless clone of the converted repository, with PyYAML alone installed, exits 0 and prints a verdict; and it exits 2 given a `--root` that is not a readable tree
**And** the verdict still moves on structural drift only, and a story count never moves it; `herald deck currency` prints the script's report unchanged; doctor's deck-currency source still runs the script and imports no `pyforge.herald`; the guard of marshal Story 139.1 finds no store path literal in the script; herald's own check of Story 74.1 lists `tests/scripts/test_deck_currency.py` and its fixtures, exits 0 on them and exits 1, naming the file and line, on a store path literal planted in the test, shown red first; and the Story stops and asks if the two store modules import anything beyond the standard library, or need `uv` or an installed package to read a plan's status, or if the prefixes are kept only in code and cannot be read as data in a blobless clone with PyYAML alone
**Status:** backlog (released by the operator on 2026-12-11; Story 74.4 also waits on Story 74.3, marshal Story 139.1 and steward Stories 164.3, 164.4 and 164.10)

### Story 74.5: herald's contract test, docs sources, skill and persona follow the store and the one skill tree

As an agent that reads the herald skill or a herald docs page before it touches the package,
I want every path they give to a companion of herald's Spec, and to the skill and the persona themselves, to be where the move left it,
So that the contract test judges the real file and no page cites a folder that is gone.

**Type:** chore • **Effort:** M • **Deps:** S-74.1, S-74.2, S-74.3, S-74.4, marshal:S-139.1, steward:S-164.2, steward:S-164.3, steward:S-164.7 (Skill Forge 12 beside v7), steward:S-164.9 (every skill is a real folder under `.agents/skills/`), steward:S-165.4 (the guard and its baseline) • **FR/AD:** spec-pyforge-herald CAP-62 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-17.4; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py`, `src/shared/packages/pyforge-herald/tests/meta/test_release_comms_routing.py`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py`, `src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py`, `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py`, `src/shared/packages/pyforge-herald/tests/meta/test_slides_generator_routing.py`, `src/shared/packages/pyforge-herald/README.md`, `src/shared/packages/pyforge-herald/web/README.md`, `src/shared/packages/pyforge-herald/pixi.toml` (a comment), `docs/how-to/presentation-deck.md` (its `sources:` and four body paths), `.claude/skills/pyforge-herald/` at the path steward Story 164.9 moves it to under `.agents/skills/` (a new version folder, `skill-brief.yaml`, the `active` link and the depth-1 `SKILL.md` link), `.claude/skills/bmad-agent-herald/SKILL.md` and `.claude/skills/bmad-agent-herald/customize.toml` at the path that Story moves them to, `_bmad-output/projects/pyforge-herald/planning-artifacts/marshal-policy.toml` (lines 254 and 440, where the conversion carries the file), `AGENTS.md` (the SKF block, through `skf-export-skill` only), the baseline of steward Story 165.4's guard (herald's group only)
**Given** `test_public_contract.py` reads `contract.md` from `_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/`; `test_release_comms_routing.py` reads steward's adoption register from steward's Spec folder; `test_deck_history.py` and `test_dossier_structure.py` build or read a planning path; `docs/how-to/presentation-deck.md` lists five files of the Spec folder under `sources:` and names three of them in its body; the compiled skill 0.1.9 names `contract.md` and `bridge-protocol.md` by that folder; the persona reads its config from a file v7's cleanup removes; the Spec folder holds `contract.md` and ten other companions; the rehearsal's fold deleted a Spec folder and did not archive it; three of herald's test files name `.claude/skills` on 24 lines, as a joined path or a string, the persona's `SKILL.md` on 5 and its `customize.toml` on 1, and lines 254 and 440 of herald's `marshal-policy.toml` name `.claude/skills/bmad-agent-herald/**`; after steward Story 164.9 every skill is a real folder under `.agents/skills/`, `.claude/skills/` holds one link for each, and git matches no path below a link; and the contract test reads a capability as `CAP-n` or `spec-<slug>:CAP-n`, `cli.py` citing one on 17 lines and `contract.md` on 30
**When** each test finds its file through `pyforge.core.planning_store`, where steward Story 164.3 carried it; the how-to's `sources:` and body name the carried paths and its `verified:` date moves; the two READMEs and the comment name the initiative folder; the skill is rebuilt with `skf-update-skill` at the Forge tier from the sources Stories 74.1 to 74.4 left, its [MANUAL] blocks preserved, and exported with `skf-export-skill`; the persona reads its config as steward Story 164.2 leaves every station persona's; the three test files, the persona's two files and the two policy lines name the skill and the persona under `.agents/skills/`, and the rebuilt version folder is written there (ruling (bd), "One real tree for everything"); and the contract test reads a capability by its prefixed id (ruling (be), "Prefix every Spec"), telling another Spec's capability from herald's own by its prefix, and still reads today's forms until steward Story 165.13 has rewritten the citations in `cli.py` and `contract.md`
**Then** `pixi run -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_public_contract.py -q` exits 0 on the converted store and fails, naming the path it looked for, when the companion is absent, and fails, naming the verb, on a planted citation of another Spec's capability whose number the verb's row lists for herald's own, shown red first; a unit test fails when a file under herald's `tests/` holds a string constant that names `planning-artifacts`, or names or builds a path under `.claude/skills`; every `[SRC]` and `[AST]` citation of the new skill version resolves at its line, and the skill names no `planning-artifacts/` path and no `.claude/skills/` path; `test_skf_skill_and_persona.py`, `test_release_comms_routing.py` and `test_slides_generator_routing.py` exit 0; and doctor's documentation currency passes on `docs/how-to/presentation-deck.md`
**And** the dated comment in `webhook.py` stays as written; `test_agent_surface_and_changes.py` still asserts that no Tier-3 path reaches the agent surface, by the name `pyforge.core.planning_store.execution_dir` gives it; the SKF block of `AGENTS.md` moves only through `skf-export-skill`, and the root stays within its cap; the version folders already tracked are not edited; herald's group of steward Story 165.4's baseline holds, after this Story, no row but those of files Story 74.6 rewrites, each carrying that reason, and the guard exits 0; the SKF block of `AGENTS.md` gives the skill's root under `.agents/skills/`; herald changes no workflow, the herald paths of `.github/workflows/pyforge-station-tests.yml` being steward's; both halves of herald's suite pass on the branch with the decks' prose and derived files not yet refreshed, since Story 74.6 runs after the merge (ruling (av)), and the Story names any test that needs that refresh and stops and asks rather than refresh a deck; and the Story stops and asks if a companion is not in the converted store, if Skill Forge 12 cannot rebuild on the v7 tree, or if the rebuild writes a real folder into `.claude/skills/`
**Status:** backlog (released by the operator on 2026-12-11; Story 74.5 also waits on Stories 74.1 to 74.4, marshal Story 139.1 and steward Stories 164.2, 164.3, 164.7, 164.9 and 165.4; retitled 2026-12-07 on ruling (bd), and its ledger key keeps the slug of the title it was minted with)

### Story 74.6: the dossier, the decks and herald's docs pages state the v7 present

As a reader of the dossier, a station poster or a herald docs page after the move,
I want each to describe the chain the estate runs on,
So that no page teaches a sprint ledger, an `epics.md` or a `SPEC.md` that no longer exists.

**Type:** docs • **Effort:** L • **Deps:** S-74.1, S-74.2, S-74.3, S-74.4, S-74.5, marshal:S-139.*, doctor:S-83.*, scribe:S-44.*, steward:S-164.*, steward:S-165.* (every Story the execution pull request carries, steward's cutover Story 165.9 among them: the pull request has merged) • **FR/AD:** spec-pyforge-herald CAP-64, CAP-65 and CAP-66 (the refresh run; realized, no text change beyond the clauses of 2026-12-06 as amended 2026-12-07), with CAP-2's phrase on the sprint ledgers re-worded; FR-16.1 and FR-16.4 hold; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `docs-site/src/content/dossier/dossier.yml`, `presentations/pyforge-*/` (the ten station decks: sources, facts and every derived file `herald deck sync-all` rewrites), `presentations/agentic-sdlc/`, `presentations/README.md`, `docs/how-to/presentation-deck.md`, `docs/how-to/troubleshoot-herald-moments.md`, `docs/reference/herald-web-dashboard.md`, `docs/reference/herald-webhook-endpoint.md`, `docs/explanation/herald-four-moments.md`, `docs/how-to/run-herald-live-backend-locally.md`, `docs/how-to/record-progress-claims-and-notices-with-herald.md`, `docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md`, `src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` (new) and its kept list under `src/shared/packages/pyforge-herald/tests/meta/data/` (new), the baseline of steward Story 165.4's guard (herald's group only)
**Given** on 2026-12-06 the dossier names a retired artifact on 11 lines (the seed as a Dream plus its memlog, the story spec, the sprint ledger and `epics.md` that `ledger-query` reads); 91 tracked text files under `presentations/` do on 489 lines, 49 of them derived HTML; herald's docs pages do on 19 lines; CAP-66's refresh run is one Story and one pull request, reviewed once by a human, on the operator's laptop (operator ruling of 2026-11-28); ruling (d) of 2026-12-06 lands the move as one execution pull request, and by operator ruling 2026-12-07 (av), "Own run after the merge (Recommended)", this refresh does not ride it: it is its own run after the merge, which closes the Spec memlog's question OQ-CAP-66-1; steward Story 165.9, the cutover and the one Story that requires full `detectors-ci` and full `pr-preflight` exit 0 on the branch (ruling (p)), waits on Stories 74.1 to 74.5 and not on this one, and this one waits on it; on four lines the dossier gives the foundry seed, or what a Frame names, as a Dream and its memlog; and 22 tracked files under `presentations/` name `.claude/skills/` and three name a path under `docs/governance/spec-`
**When** the execution pull request has merged, so that every Story its Deps name has landed and each station's verbs, contract and store are final on `main`; the run is a refresh run of its own, one Story and one pull request on `main`; `herald deck sync-all` re-derives the facts and every derived file whose inputs moved; `scripts/deck_currency.py --root . --json` is run, and each finding it reports is fixed in the source it names; the dossier's prose and the docs pages are rewritten where they describe the v6 chain; and what they state of the v7 chain follows the rulings of 2026-12-07: the foundry seed is the Dream, the initiative ticket and that ticket's memlog (ruling (as), "Dream, ticket and its memlog (Recommended)"), the program holds nine initiatives and eighteen Specs (rulings (ah), (ai) and (bf)), a skill is named at its path under `.agents/skills/` (ruling (bd)), and a capability is cited by its prefixed id, as steward Story 165.13 leaves live citations (ruling (be))
**Then** `python scripts/deck_currency.py --root . --json` prints `"verdict": "current"`; `pixi run -e pyforge-herald pyforge-herald-live-test` exits 0, the tests of `tests/unit/test_dossier_structure.py` and `tests/unit/test_deck_history.py` among them; a second `herald deck sync-all` on unchanged inputs writes no file; `pixi run -e site pages-check` exits 0; and `pixi run --frozen -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/meta/test_v7_present_wording.py` exits 0 on the tree and exits 1, naming the file and line, when the dossier, a station deck's source file (its `facts.yaml`, its poster source and its README) or one of the herald docs pages this Story lists carries `sprint-status-ledger.yaml`, `epics.md`, `SPEC.md`, `bmad-spec`, `sprint-ledger-sync`, `.claude/skills/` or `docs/governance/spec-` on a line the test's tracked kept list does not name; each kept row names a line that states history, with its reason, and a kept row whose line no longer carries a listed name fails, so the list only shrinks; the test is shown red first on a planted line in a fixture page, and it never reads `archive/`
**And** no page or deck names a Story, Epic or pull-request id, and none tells the move as a dated narrative; each docs page's `verified:` date moves and doctor's documentation currency, as doctor's Epic 83 leaves it, passes on it; herald's group of steward Story 165.4's baseline is empty after this Story; archived decks under `archive/presentations/` are not touched; publishing a poster stays the operator's act and no artifact is republished by this Story; the operator republishes the ten posters from the repo decks once this Story's pull request has merged and `deck_currency.py` reports current (operator ruling 2026-12-10 (bi), 'You republish all ten after 74.6 (Recommended)', which closes the Spec memlog's question OQ-CAP-66-2; what this clause says beyond that label, the repo decks and the two conditions, is the choice's text, the session's); the run is reviewed once by a human before it lands, and main's merge bar judges it, a local `detectors-ci` exit 0 through the full `pr-preflight`, the one bar of ruling (p) being the branch's (this plan's reading of (av)); and the Story stops and asks if a check of another station fails on `main` because of a page this Story has not yet refreshed
**Status:** blocked (held until the execution pull request has merged and the operator releases it, operator ruling 2026-12-07 (av), "Own run after the merge (Recommended)"; Story 74.6 waits on every Story of the move, its Deps naming each Epic)

## Epic 75: Herald's converted history passes v7's rules (spec-pyforge-steward:CAP-200)

Minted 2026-12-07 from the station Dream's entry of that date, "herald's part of the operator's answers on the move to BMAD v7", on the operator's rulings (am), "Judge everything by v7 rules", (an), "Rewrite until clean", and (au), "After the merge; gates flip when clean (Recommended)", of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"). By (bf), "Confirm all seven (Recommended)", the rewrite of converted history runs station by station through the v7 dispatch, as its own Epics on main. The capability is steward's: `spec-pyforge-steward:CAP-200`, converted history is rewritten until it passes v7's rules, which steward's lane mints in the same change. No capability of `spec-pyforge-herald` is minted or amended for this Epic, and the PRD registers no requirement for it. Every station has such an Epic (steward 166, marshal 140, doctor 84, scribe 45, atlas 58, mason 52 and warden 39), and doctor's Epic 84 also holds the two Stories in which `ticket-trace` and `spec-lint` start failing a pull request, each once its count is zero.

Where it starts, as far as it can be read on 2026-12-07 at `0c3827120e`: herald's store is v6. `spec-pyforge-herald` holds 67 capabilities, and herald's ledger held 210 story keys and 74 epic keys before this change. The rehearsal ran `spec_lint.py` and `tickets.py trace` on warden's converted store only: 208 lint findings, 17 of 69 declared ids with no cover, 25 of 101 plans missing an id once the ids were repaired, and 55 plans with no `baseline_revision`. No count exists for herald, so each Story takes its own counts when it is built.

Amended 2026-12-10 on the independent review of this planning change. By operator ruling 2026-12-10 (bl), "Prefixed REQ ids (Recommended)", the lines a conversion derives from herald's PRD take prefixed `REQ` ids, and Story 75.1's Given follows. Story 75.2 follows v7's migration rule for `baseline_revision`, which `spec-pyforge-steward:CAP-200` states once for every station: the plans that lack one are listed and none is inferred. That rule is the plan's reading of ruling (an), "Rewrite until clean", and not a ruling.

**HARD boundaries:**
- Both Stories are minted `blocked` with no story spec, and each is held until the execution pull request has merged and the operator releases it. Only the operator flips a `blocked` key.
- They run on `main` after the move, through the v7 dispatch (rulings (au) and (bf)). While the execution branch is open nothing of this Epic lands (ruling (o), "Freeze planning on main (Recommended)").
- A requirement line changes only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n), "Through bmad-agent-po (Recommended)"). When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move; a batch takes the next Story number of this Epic.
- A rewrite changes wording. It changes no capability's id, prefix, marker or date, no story's status, and no epic's or story's number, so no figure herald shows moves with it. A Story stops and asks where a rule cannot be met without one of those. This boundary is the plan's, not a ruling's.
- No dated entry of `docs/dreams/pyforge-herald.md` is edited, and no archive copy: not the archived `SPEC.md`, not an archived memlog, nothing under `archive/`.
- `ticket-trace` and `spec-lint` stay advisory, with their findings counted, while these Stories run (doctor Story 83.11). The Stories in which each starts failing a pull request are doctor's, in its Epic 84, and wait on these.
- Herald plans no detector and changes no file another station's Spec governs. A generated page is regenerated by its generator and never by hand.
- By ruling (ag), "Story file frontmatter (Recommended)", each Story declares its surface and difficulty in its story file's frontmatter once the conversion has carried it there. No flag: both are chores.
- Epic 75's number is re-checked against origin/main's highest herald Epic before this block merges and before each merge of main into its branch.

### Story 75.1: the requirement lines of herald's initiative pass spec_lint.py

As the operator who wants `spec-lint` to judge herald's Spec as it judges new work,
I want every requirement line of herald's initiative ticket rewritten until v7's linter passes it,
So that the check can start failing a pull request without a baseline of herald's old wording.

**Type:** chore • **Effort:** L • **Deps:** steward:S-165.9 (the cutover: the execution pull request has merged), doctor:S-83.11 (the two checks as advisory sources, with their counts) • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here for herald's initiative; no text change in this station's Spec at this mint); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** herald's initiative ticket and its `.memlog.md`, where steward Stories 164.3 and 164.4 leave them (no path is named here, since the store is v6 on 2026-12-07); `docs/reference/roadmap.md` (regenerated by `docs-roadmap`, only if a title it prints moved)
**Given** the execution pull request has merged, so herald's Spec is the requirement lines of its initiative ticket, each with its prefixed id as steward Story 164.4 leaves it, and the lines the conversion derived from herald's PRD carry prefixed `REQ` ids (operator ruling 2026-12-10 (bl), "Prefixed REQ ids (Recommended)"; the form `<PREFIX>-REQ-<n>`, the `(FR-<n>)` kept as provenance, and the fallback to `R<n>` where steward Story 164.4 finds that v7's scripts refuse that form are the choice's text, the session's); v7's `spec_lint.py` judges a requirement line by v7's rules; on warden's converted store the rehearsal counted 208 findings (115 `ears-missing-pattern`, 79 `ste-sentence-length`, 14 `ste-vague-qualifier`), nearly all on lines the conversion carried over word for word, and it counted no other station; herald's Spec holds 67 capabilities on 2026-12-07, each one long line with an intent and a success clause; doctor Story 83.11 relays the linter as an advisory source with its count; and a handle kept after an id is not counted by the linter's word limit unless the handle holds a colon
**When** the Story first takes the linter's count on herald's initiative ticket and records it; each requirement line with a finding is rewritten until it passes, through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first; a line's meaning, its `verified:` lines and what a reader of herald's outputs can check against it are kept; and `bmad-agent-po` splits the work into batches when one build cannot hold it, each batch recording its own share of the count
**Then** `spec_lint.py`, run with its switch that fails on findings, exits 0 on herald's initiative ticket, shown failing first at the count taken; the Story's evidence holds the count before, each batch's share and the count after, 0; `tickets.py trace` declares the same ids before and after, none added, lost or renumbered; and the diff of the Story changes no id, prefix, marker or date of a requirement line
**And** both halves of herald's suite pass (`pyforge-herald-test` and its live half); `python scripts/docs_roadmap.py --check` exits 0, after one regenerate if a title the page prints moved, with every shipped-by-quarter and `ready` figure as before; `python scripts/deck_currency.py --root . --json` prints the verdict it printed before the Story; no dated entry of `docs/dreams/pyforge-herald.md` and no archive copy is edited; doctor's advisory count of `spec-lint` findings on herald's initiative reads 0; and the Story stops and asks if a line cannot pass without a change of its meaning, or if a requirement line the conversion derived from herald's PRD cannot pass without a change to the PRD text it was derived from
**Status:** blocked (held until the execution pull request has merged and the operator releases it)

### Story 75.2: herald's plans and entries pass tickets.py trace

As the operator who wants `ticket-trace` to judge herald's history as it judges new work,
I want every plan and entry of herald's initiative to trace to the requirement it realized,
So that the check can start failing a pull request without a baseline of herald's old gaps.

**Type:** chore • **Effort:** L • **Deps:** S-75.1, steward:S-165.9 (the cutover: the execution pull request has merged), doctor:S-83.11 (the two checks as advisory sources, with their counts) • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here for herald's initiative; no text change in this station's Spec at this mint); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** the epic files, entries and plans of herald's initiative, where steward Stories 164.3 and 164.4 leave them (no path is named here, since the store is v6 on 2026-12-07); herald's rows of doctor's `ticket-trace` baseline, which only shrink
**Given** the execution pull request has merged; v7's `tickets.py trace` reports, for an initiative, the ids it declares, the ones no epic or entry covers, a cover that names no declared id, a cover that differs between an epic's two places, and the plans that name no id; on warden's converted store the rehearsal counted 17 of 69 ids with no cover, 25 of 101 plans missing an id after the ids were repaired, and 55 plans with no `baseline_revision`, and it counted no other station; herald's ledger holds 210 story keys in 74 epics on 2026-12-07 before this change, most `done`; herald's Spec absorbed earlier Specs, so a bare `CAP-n` or `HER-n` in an old plan is not always herald's own capability of that number, and each absorbed capability's line names its old Spec and number; and doctor Story 83.11 relays the trace as an advisory source beside a baseline that only shrinks
**When** the Story first takes the trace's counts on herald's initiative and records them; each id with no cover, each cover that names no declared id, each cover that differs between an epic's two places and each plan that names no id is cleared by writing, in the epic's cover in both its places, the entry's `covers` or the plan's text, the prefixed id of the requirement that work realized, read through the Spec's own provenance markers before a bare number is called herald's; a `done` plan's record of what was built is not rewritten, only its trace to a requirement; and `bmad-agent-po` splits the work into batches when one build cannot hold it
**Then** `tickets.py trace` on herald's initiative reports no id without a cover, no cover of an undeclared id, no cover that differs between an epic's two places and no plan without an id, shown at the counts taken first; doctor's `ticket-trace` source reports no finding for herald and its baseline holds no row for herald's initiative; and the Story's evidence holds each count before, each batch's share and each count after, 0
**And** both halves of herald's suite pass; every station's `stories_epics`, `stories_open` and `stories_built` figure and every roadmap figure are as before the Story, and the evidence records both; no story's status, no epic's or story's number and no requirement line is changed by this Story; no dated entry of `docs/dreams/pyforge-herald.md` and no archive copy is edited; a plan of herald's that has no `baseline_revision` is counted at the start and listed in the Story's evidence, and the Story writes none and infers none from git: v7's migration rule keeps a `baseline_revision` only where the record holds a trustworthy one and lists the missing ones, never inferring them (`.claude/docs/bmad-v7-knowledge-base.md`), neither `tickets.py trace` nor `spec_lint.py` reads the field, and `spec-pyforge-steward:CAP-200` states the rule once for every station (v7's migration rule, the plan's reading of ruling (an), "Rewrite until clean"); and the Story stops and asks if a requirement has no epic or plan that realized it, or if a plan realized a capability the absorbed Specs' markers cannot place
**Status:** blocked (held until the execution pull request has merged and the operator releases it)
