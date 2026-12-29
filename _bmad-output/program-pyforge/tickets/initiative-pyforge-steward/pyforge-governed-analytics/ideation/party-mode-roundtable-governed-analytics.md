---
title: "Party mode round-table: the contested calls of governed-analytics"
skill: bmad-party-mode
mode: session
flags: --non-interactive
roster: installed (Mary, John, Winston, Sally, Sofia, Murat, Amelia)
created: 2026-12-28
status: complete
---

# Party mode round-table: the contested calls

Produced by `bmad-party-mode` with `--non-interactive` (the one non-interactive path its SKILL.md allows), `session` mode: one mind
voices every persona. Intent: settle, or name as open, the calls the brief, the BRD and the research leave contested. The operator is
"at the party" only through the brief's words, quoted where used.

---

🧪 **Murat:** I'll start, because nobody else will. The operator wrote, quote, "after you build you can also run automated user and
functional tests." That's my whole brief. Playwright, behaviour specs, every journey. Which runner?

👩🏻‍💻 **Amelia:** Python. The product is Python end to end — Django portal, JupyterHub config, Airflow DAGs, Superset config. One
language, one `pytest`, one lock.

🧪 **Murat:** And no retries, no sharding, no screenshot diffing. The research is blunt about it. I want flake classification.

👷🏿‍♂️ **Winston:** Then we take the hit where it's cheap. `pytest-rerunfailures` for retries with a flake report, `pytest-xdist` for
parallel, split by marker per wave. Screenshot diffing on a JupyterHub spawn page is noise anyway — the spawn page changes with every
theme bump.

👩🏿‍🎨 **Sally:** Not noise for the portal. The portal is ours. If a group-gated tile shows for the wrong group, I want to *see* it.

🧪 **Murat:** Then assert the tile's absence in the accessibility tree. That's deterministic. Screenshots are a crutch.

👩🏿‍🎨 **Sally:** Fine. But axe checks on every portal page. WCAG 2.2 AA. Non-negotiable.

🧪 **Murat:** Agreed. `axe-playwright-python`. Python wins, with pytest-bdd for the Gherkin. Write it as an ADR so nobody relitigates.

👨🏼‍💼 **John:** Before we bless the tool, what's the *environment*? A Playwright suite that only runs on a laptop isn't a gate.

👷🏿‍♂️ **Winston:** Three tiers. Unit and contract on plain CI. Admission proofs on MicroShift in a container — it serves real SCCs and
rejects a fixed UID; GitLab does exactly that. Full journeys on the client's test namespace after deploy, the same feature files.

👩🏾‍🔬 **Mary:** Open question I won't let go: will the client allow a privileged container on its CI runners? MicroShift needs one.
If not, admission proofs run in a dedicated OCP test namespace, and that's slower.

👷🏿‍♂️ **Winston:** Then the overlay decides. The test harness takes a `--target` and doesn't care.

🧪 **Murat:** And the login. You can't Playwright your way through a corporate MFA prompt.

👷🏿‍♂️ **Winston:** Keycloak in CI as the stand-in IdP. It does the device grant. In the client env, a test client with a
client-credentials grant and a test user group, owned by the client's IAM team. That's an operator act, not ours.

👩🏽‍💼 **Sofia:** Which brings me to the thing I actually care about. Every Story has to end in runnable tests. So the harness is a
Wave 0 Story, and every later Story's acceptance criteria point at scenario tags. No tag, no `ready-for-dev`.

👨🏼‍💼 **John:** And the flags. The operator's gate wants FALSE by default and a dual-state test. This repo's product pattern says
`flag-exempt: standalone-product`. Pick one.

👩🏽‍💼 **Sofia:** Both, at different layers. The repo's `flag-exempt` is about the *estate's* flagd tree — this product doesn't live
in it. The *product's* own flags — `enable_pg_git_remote`, `enable_openlineage_receiver`, the waffle switches — get the full gate in
each Story body, with an ON and an OFF scenario. Infra-only Stories say EXEMPT with the reason. It's a discrepancy, and I'll write it
down.

🧪 **Murat:** As long as the OFF scenario is a real scenario, not a comment.

👩🏽‍💼 **Sofia:** Tagged `@flag-off`. You can grep for it.

👩🏾‍🔬 **Mary:** nebi. The README says alpha, "not recommended for production use." The BRD puts it in Wave 1B.

👩🏻‍💻 **Amelia:** It's the only thing that does pixi environments as a team service.

👩🏾‍🔬 **Mary:** That's a reason to use it, not a reason to depend on it. If nebi goes away, do notebooks still spawn?

👷🏿‍♂️ **Winston:** They must. Images are built from locks, not from nebi. nebi is the *catalogue*, not the runtime. Behind a flag in
the portal, off in production until the operator says otherwise.

👨🏼‍💼 **John:** I'm not sure that survives the first demo, but fine — it's the honest call.

👩🏽‍💼 **Sofia:** Last one, and it's mine. The brief says "a new initiative." The store has nine, hard-coded. This product lands as a
Spec unit under steward, like machine-setup. It mints steward epic numbers. That's an operator call.

👨🏼‍💼 **John:** Write it in the PR in plain words. Don't bury it.

🧪 **Murat:** And I still want screenshot diffs on the portal someday.

👩🏿‍🎨 **Sally:** Someday. Not this plan.

---

## Takeaways (read back at wrap-up)

1. **ADR: Python acceptance stack** — pytest + pytest-bdd + pytest-playwright, with `pytest-rerunfailures` (flake report),
   `pytest-xdist`, `axe-playwright-python` (WCAG 2.2 AA); no screenshot diffs in v1. Murat holds out for portal visual diffs later.
2. **ADR: three test tiers** — unit/contract on CI; SCC admission on MicroShift-in-container (or a client test namespace when
   privileged containers are refused); full journeys against the deployed overlay with the same feature files.
3. **Test IdP** — Keycloak (device grant) in CI; in the client env a client-credentials test client and test groups owned by the
   client's IAM team (operator act).
4. **Wave 0 test-harness Story**; every later Story's acceptance criteria cite scenario tags.
5. **Flag gate at two layers** — `flag-exempt: standalone-product` in frontmatter (estate flagd), the product's own flags gated in the
   Story body with `@flag_on`/`@flag_off` scenarios; recorded as a discrepancy.
6. **nebi** is catalogue, not runtime, and stays off in production until the operator says otherwise.
7. **Spec unit under steward**, minting steward epic numbers — named in the PR as an operator call.
