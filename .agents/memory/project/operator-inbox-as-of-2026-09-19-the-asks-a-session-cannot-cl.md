---
name: "operator-inbox-as-of-2026-09-19-the-asks-a-session-cannot-cl"
description: "Asks only the operator can close, numbered; read each item's own state, as several earlier ones are closed"
metadata:
  type: project
---

Close each item by editing its DW row (status: done + verified line) or, for (5)/(6), by updating this entry. Older leftovers found in the same closeout and recorded the same day: (7) marshal 46.5's story key is poisoned by PR #1448's branch name — re-mint as 46.11 before Epic 46 dispatches (marshal DW-OPS-2026-09-19-3); (8) the headroom MCP entry points at a removed worktree's interpreter and the plugin:github MCP has a malformed auth header — operator-level Claude config (marshal DW-OPS-2026-09-19-4); (9) .gitignore:740 unanchored data/ swallows packaged JSON schemas, and 17 merged sibling/agent worktrees await removal (steward DW-OPS-2026-09-19-5). Mechanism to stop this recurring: scribe Dream item (11), 2026-09-19.

**2026-11-28: asks folded in from records archived by scribe Story 37.1, each re-verified that day.**

(10) Delete six merged branches on `origin`; the session hook refuses an agent's delete of an already-merged branch: `cfe-net-paths-2026-10-14`, `dispatch/pyforge-steward/102.2`, `docs-bodies-and-fleet-test-2026-10-14`, `pages-redesign-complete-2026-10-15`, `pages-redesign-dreams-2026-10-13`, `pages-redesign-lane-b-2026-10-15`. All six are listed by `git ls-remote --heads origin`. Re-checked 2026-11-28: a seventh merged branch, `live-shard-durations-2026-11-26`, is also still on `origin` (`git merge-base --is-ancestor` reads it merged).

(11) Delete the folder on the operator's machine that holds the two bmad-drift stray patches moved out of the tree on 2026-10-16 (`pyforge-marshal/implementation-artifacts/parked-diffs/28.2-2026-08-31.patch` and `pyforge-marshal/implementation-artifacts/saved-patches/73-1-intent-gap-attempt-2026-10-01.patch`). Both are still there.

29 tags under `refs/tags/preserve/` and `refs/tags/archive/` exist locally and not on `origin` (`git tag -l` against `git ls-remote --tags origin`); how the 2026-10-23 twins were written is `project/2026-10-23-the-8-legacy-refs-marshal-story-87-18-newly-lists.md`.

(13) Publish `nebari-infrastructure-core` 0.17.0 to the SelfExplainML channel. `recipes/nebari-infrastructure-core` is at 0.17.0, the channel serves only 0.14.0 (api.anaconda.org), `pixi.lock` resolves 0.14.0, and `pixi.toml`'s floor comment waits on the publish.

(14) Two EGM decisions. First, whether to sample 60 of the 918 medium and low findings the 2026-11-05 audit left untriaged (about $11; a first pass over all of them is about $175): `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md`. Second, STW-D-F1, gating `deploy nic down --auto-approve` on a cloud config: the triage rejected it on the operator's 2026-11-01 ruling that the `--yes` consent covers `deploy nic up` only (`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/egm-audit-2026-11-05.md`, row STW-D-F1); confirm that before Story 118.3's first cloud run, or overturn it.

(15) File the pixi global-trampoline non-UTF-8 panic upstream (prefix-dev/pixi) from the operator's own terminal; agents never write to other repositories. No such issue was found on 2026-11-28 (`gh search issues --repo prefix-dev/pixi "trampoline UTF-8"`).

(16) Archive the `OT-FT-CDO/auto-recipe` repository on GitHub, retired by the operator's ruling of 2026-09-29 (Mason and conda-forge-expert cover it); `gh api repos/OT-FT-CDO/auto-recipe --jq .archived` read `false` on 2026-11-28.

(17) File the Nebari upstream findings from the attended NKP runs of 2026-10-31: the data-science-pack `backchannelURL` does not cover the hub admin API (`KC_REALM_API_URL` is the workaround); `landingPage.iconLight`/`iconDark` exist in chart 0.1.7 but not in the operator 0.1.0-alpha.20 CRD; Keycloak's heap sizing on rootless kind.

State on 2026-11-28 (after the operator's rulings of that day; PR "operator inbox and the scribe skill"):

- (10) Ready for the operator: all seven branches re-checked merged (`git merge-base --is-ancestor` against `origin/main`). One command deletes them: `git push origin --delete cfe-net-paths-2026-10-14 dispatch/pyforge-steward/102.2 docs-bodies-and-fleet-test-2026-10-14 pages-redesign-complete-2026-10-15 pages-redesign-dreams-2026-10-13 pages-redesign-lane-b-2026-10-15 live-shard-durations-2026-11-26`. 120 merged branches in all sit on `origin` outside the protected namespaces (`gitops/`, `attempt-preserve/`, `loop/`, `preserve/`, `archive/`); deleting the rest is the operator's call.
- (11) Closed 2026-11-28: the folder is deleted, on the operator's ruling "Delete permanently", after both patches were checked (stories 28.2 and 73.1 read `done`). The 28.2 patch keeps a second hard link in another folder on the operator's machine.
- (12) Closed 2026-11-28: the operator's two `--push-reviewed` runs pushed all 25 reviewed rows through the content gate (20, then 5). Four tags stay local: the two legacy lightweight copies, whose annotated twins are on `origin`, and `refs/tags/archive/heads/archive/crewai-toolkit-wip-2026` and `preserve/unbound/hand-6069fa46`, whose source branches are gone, so the re-inventory no longer lists them (a plain `git push origin <tag>` would skip the gate; the operator's call). Was ready for the operator: marshal Story 129.2 marked the 27 manifest rows `reviewed` after a secret-shape scan of every commit each tag would publish (0 hits). The two tags outside the manifest are legacy lightweight copies of two of the 27 and stay local. One run pushes at most 20 tags (`DEFAULT_PUSH_CAP_PER_RUN` in `pyforge.core.preserve_refs`); run the same command twice, and expect each run to rewrite the manifest's `written_at` in the primary checkout (commit that, or restore it).
- (13) Superseded 2026-11-28: nic is on conda-forge (feedstock `conda-forge/nebari-infrastructure-core-feedstock`, 0.18.0 for linux-64, linux-aarch64, osx-64, osx-arm64, win-64 and win-arm64), so no SelfExplainML upload is needed. Closed 2026-11-28 by steward Story 151.1: `pixi.toml` takes nic from conda-forge at `>=0.18.0` on every platform the pyforge-steward feature solves, and the SelfExplainML channel row in `docs/governance/pin-policy.yaml` is retired. The locally built 0.17.0 artifact in the operator's local cache is not needed and can be deleted.
- (14) Ruled 2026-11-28. (a) "Run the 60 sample": done, marshal Story 129.1; 18 accepted, 38 rejected, 4 deferred; recommendation: do not triage the remaining 858 (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md` § Sample). (b) STW-D-F1: "Confirm: no gate"; `deploy nic down --auto-approve` stays ungated.
- (15), (17) Closed 2026-11-28 on the operator's ruling "only save locally": the issue texts stay drafts on the operator's machine (15 for prefix-dev/pixi; 17a NIC Keycloak heap, 17b NebariApp CRD icons, 17c data-science pack admin API) and are not filed upstream; sessions do not propose filing them again. The drafts predate the estate's move to NIC 0.18.0 (steward Story 151.1), so 17a may no longer hold.
- (16) Ready for the operator: `gh repo archive OT-FT-CDO/auto-recipe --yes`.

(18) Closed 2026-11-28: the operator ruled "accept all 18 and fix them in a single pr"; the fixes land with marshal Epic 130 and its siblings. Was: rule on the 18 accepted findings of the 2026-11-28 EGM sample (accept all, or name the ones to drop); scribe Story 38.1 already fixes S45 and S47. Table: the research file above, § Sample, "Accepted findings".

**2026-11-29: asks from the herald currency PR (branch `herald-currency-2026-11-28`; herald Epic 67, doctor 74, scribe 40, steward 152, marshal 132 and 133).**

(19) Closed 2026-11-29: after PR #2457 merged, `sprint-ledger-sync` for herald, doctor, scribe, steward and marshal restored the feed keys and `story-status-check` exited 0.

(20) Closed 2026-11-29 by herald Story 68.1, on the operator's rulings "complete remaining in one pr", "Posters only" and "Sun 20:00 Chicago": a session published the ten station posters as private Claude Artifacts on the operator's instruction and recorded each in `presentations/<slug>/published.json`; the weekly routine "Herald deck currency (weekly)" runs `scripts/deck_currency.py --root . --json` on the default branch and republishes a private status page when the verdict or its drifted decks change. Where each lives, and the first run, are in Story 68.1's Spec Change Log.

(21) Closed 2026-11-29 on the operator's rulings: docs-currency keeps dating a page's sources by commit (DW-doctor-74-2-1 resolved); doctor's deck-currency source warns once per drifted deck (doctor Story 75.1, DW-doctor-74-1-1 resolved); warden discovers requirements.txt and the PyPI lockfiles (warden Story 36.1, DW-warden-cap2-2026-11-28-1 resolved).

Enforcement: prose — this record
