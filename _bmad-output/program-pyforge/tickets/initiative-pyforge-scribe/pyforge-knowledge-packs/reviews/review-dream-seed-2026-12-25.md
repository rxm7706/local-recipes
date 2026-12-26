# Review of the Dream seed

One fresh session read the seed of `docs/dreams/pyforge-knowledge-packs.md` and the Spec unit as committed at `586e0889`. It
changed no file. Saved on 2026-12-25 after an audit found that the answer stood only in the message of commit
`cfa50165`. The findings follow as the reviewer wrote them, but for two citations spelled so that the citation checks can read them.

## What became of them

`cfa50165` answered them on the day, and later rulings closed what was left open.

| Finding | Outcome |
|---|---|
| B1, B2 | Fixed in `cfa50165` |
| S1 | The hold was marked as a recommendation; the operator ruled it (ruling 15) |
| S2 to S5 | Fixed |
| S6 | Fixed: the lead session's readings are marked as readings |
| S7 | Became an open question; ruled (ruling 20) |
| S8, S9 | Fixed; the two numbers are ruled (ruling 21) |
| S10, S11 | Became open questions; answered by ruling 11 |
| S12 | Fixed |
| N1 | Answered by rulings 18 and 24 |
| N2, N3, N5, N6 | Fixed |
| N4 | Fixed, but for "EGM" and "spikes", which stand unexplained |
| N7 | Replaced by ruling 13, the full set of documents |
| N8 | Fixed: the ticket names the Dream, and the unit has its prefix row |

## The findings

### Review of commit 586e0889 (pyforge-knowledge-packs Dream and Spec unit)

Read-only review, 2026-12-25. No file in the worktree was changed.

Short names used below:

- DREAM = `docs/dreams/pyforge-knowledge-packs.md`
- KEDRO = `docs/dreams/pyforge-pipeline-workbench.md`
- TICKET = `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md`
- ST = `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward`
- SCR = `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe`

#### Blockers

##### B1. Ruling 10 says "both". It is carried for one product only, and the conflict with the other is not named

- DREAM:116-118 quotes "ok this is a problem if both need their own repository - i wanted everything to be in a single repository / monorepo style - built here in local recipes ...".
- The first product still says the opposite:
  - KEDRO:129-130, ruling 4: "make this a fresh foundary product".
  - KEDRO:8-10: "users, releases and repository".
  - TICKET:575: this repository holds "none of its code".
  - ST/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md:1185-1193 (pyforge-pipeline-workbench:AD-56): each merge goes to a public repository.
  - ST/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md:1950: "publish that one folder to a public repository".
- The commit adds nothing on the pyforge-pipeline-workbench side: no memlog line, no open question.
- DREAM:19-20 says this repository holds "the plans and, by ruling 10, the code". Read plainly, that includes pyforge-pipeline-workbench's code, against TICKET:575.

Change:

- DREAM:19-20: "of which this one holds the plans and, by ruling 10, this product's code".
- Add an open question to DREAM, and one `(decision)` or open-question line on steward's memlog and TICKET § Notes: "Ruling 10 says 'both'. KEDRO ruling 4, TICKET's 'none of its code' line and pyforge-pipeline-workbench:AD-56 are not changed here. Does the ruling change them?" The operator answers it.

##### B2. Open question 3 states something about KEDRO that is not there

- DREAM:183-185: "The first product's Dream asks the same of itself and of a tier for products. One answer should serve both."
- KEDRO asks no question about where its code sits. KEDRO:330-331 (question 1) asks about a tier for products in the planning store. KEDRO:333 (question 3) asks how the code reaches the public. KEDRO:110-112 is a statement, not a question.
- The first product has in fact decided the folder: pyforge-pipeline-workbench:AD-56 (arch spine :1189) puts all code in `src/domains/<name>/` of the estate's product repository. It is a draft, but it is the plan.
- "One answer should serve both" speaks for the other product.

Change: "Where does its code sit in this repository? The target tree names `src/packages/` and `src/domains/<slug>/`, and this repository has neither folder. The first product's spine puts its code under `src/domains/<name>/` of the product repository (`pyforge-pipeline-workbench:AD-56`). Does this product do the same?" Delete "One answer should serve both".

#### Should-fix

##### S1. The hold on the first plan's Stories is unmarked, unruled and unenforced

- DREAM:215-216: "The first plan's tooling Stories are not to be built before the Spec of this product says what they become." The commit message repeats it.
- No operator message in the list holds them. The tree records that the operator approved the leaves: 'Approve all 19 (Recommended)' (`docs/dreams/pyforge-scribe.md`, third entry of 2026-12-25; ST/.memlog.md:3463).
- The commit touches no scribe, doctor or marshal file (`git show --stat`). No ticket carries a block, and no constraint or memlog line records the hold. "Tooling Stories" names no Story.
- A dispatch reads the tickets and can build them.

Change: ask the operator. Until then write "The lead session's recommendation, not a ruling: hold Stories X, Y, Z" with the ids. If the operator agrees, record it on each station's memlog and ticket.

##### S2. The operator quote breaks when rendered

- DREAM:51-52: the wrap puts "- what if i only have github copilot or devin\"." at the start of a line.
- Rendered with markdown-it: the paragraph ends at `.claude/docs/`, and the rest is a bullet list item. The hyphen is lost.

Change: rewrap so `docs/ - what` sits on one line.

##### S3. "Scribe's architecture spine holds one decision, AD-10" is false

- DREAM:77.
- SCR/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md:78-132 holds AD-1 to AD-10.

Change: "Scribe's architecture spine holds one decision for the plan, AD-10".

##### S4. "nine capabilities and 21 Stories, spikes and bug entries for them" is false

- DREAM:76-77.
- The count of 21 is right. 15 serve the nine. 6 do not: scribe epic 53's three entries cover SCRIBE-CAP-27 (REQ-33, REQ-34), marshal's spike covers MARSHL-CAP-298, marshal's bug MARSHL-CAP-107, doctor's bug DOCTOR-CAP-84 (the `covers` rows of each `tickets.toml`).
- DREAM:76 also counts "three entries of 2026-12-25"; the second (`docs/dreams/pyforge-scribe.md:2181`) is about nested `AGENTS.md`, not the packs. DREAM:203 says those entries "hold the first plan".

Change: "... hold nine capabilities, and the same landing added 21 Stories, spikes and bug entries, 15 of them for those capabilities."

##### S5. "It is not something another repository installs" leaves out the plan's install route

- DREAM:56-57 and 82-85.
- The first plan has a second route: a pack is taken with the Skills CLI (SCR/tickets/epic-a-knowledge-base-is-a-pack-every-harness-loads/tickets/story-the-other-four-packs-and-claude-docs-is-empty.md:41; marshal's epic-marshal-seed-lays-the-knowledge-pack-pattern.md:34). It is the operator's ruling 5.
- The list of the plan's tooling also leaves out recall (SCRIBE-CAP-48, scribe package code).

Change: "That serves this repository, and another repository takes a pack with the Skills CLI or the pattern through `marshal seed`. The tooling itself is not something another repository installs."

##### S6. A lead reading is passed off as ruling 9

- DREAM:158-159: "a Spec unit that steward carries, and planning documents written by the method's personas (ruling 9)".
- DREAM:5 says the owner is "the lead session's reading, not a ruling"; the memlog decision says "was not asked again and is the lead session's reading".
- Others not marked: DREAM:15-16 "The product gets a name of its own" (no ruling for this product); DREAM:191-192 "They become the estate's use of the product" (answers question 7 inside the question).

Change: DREAM:158-159 "Its plan follows the pattern of the first product (ruling 9). The lead session reads that as: a Dream of its own, a Spec unit that steward carries, and ...". Mark the other two "the lead session's reading".

##### S7. A non-goal nobody ruled, against words the operator gave

- DREAM:171-172: "Not a search engine. It adds no index and no retrieval service." Not marked as the lead's.
- The operator's second message: "we have existinf libraries like graphifyy, cocoindex codegraph that we can use." DREAM:100-101 (ruling 2) quotes the sentences on each side of it and leaves it out.
- The first plan does have recall of packs (SCRIBE-CAP-48); the non-goal drops it without saying so.

Change: move to open questions: "Does the product index or recall its packs, with the libraries the estate has (graphify, cocoindex, codegraph)? The lead session's default, not a ruling: no." Add the operator's sentence to ruling 2.

##### S8. A ruled part is missing from what the product is

- DREAM:112-113 rules "Growth rule" and "12 packs, 300 lines".
- DREAM:120-150 (what it looks like when real) never mentions growth. DREAM:179-182 (question 2, "all of the tooling") lists no growth rule and no coverage list.

Change: add "**Growing.** One pack covers one tool family, and a full list is answered by a family pack" to the section, add both parts to question 2, and add an open question on whether 12 and 300 are the product's numbers or this estate's.

##### S9. The body fixes mechanisms, and answers its own open questions

- DREAM:130-133 fixes a registry, an offline check, a PR failure and a shrinking gap list; 135-136 the order of a refresh; 141-142 the proof's method and the catalog mark. DREAM:160-161 says AD-10 "may" be changed by the Spec, and these are AD-10's mechanisms.
- DREAM:30 "One command later ...".
- DREAM:146-150 ("has the same parts", "needs nothing else of this estate", "keeps no private copy of the tooling") settles question 2's alternative (DREAM:182, "the rest left as scripts of this repository") and question 5.
- DREAM:37 assumes a lock file; question 9 asks what a repository without one does.

Change: keep the outcome in each paragraph (a stale pack is caught before it merges; the message names the next step) and move the mechanism to "the lead session's default". Delete the alternative in question 2, or say the body is the default and may fall.

##### S10. A question the ticket says is due "before a second foundry product" is passed by

- TICKET:792: "`pyforge-pipeline-workbench`, the operator, before a second foundry product: should products get a tier of their own in this store".
- This commit mints the second product under steward. DREAM:87-88 only reports the question. No open question in DREAM asks where this chain hangs or whether products get a tier.

Change: add it as an open question of this Dream, for the operator, and name TICKET:792 in the memlog decision.

##### S11. Two questions that decide the product are missing

- Public source: the target repository is private for good (TICKET:548; `ST/python-foundry-cutover/cutover.md:39`), the product is installed by other companies (DREAM:42-43), and no repository is made for it (DREAM:155). KEDRO:333 asks this; DREAM does not.
- Crossing: foundry is rebuilt from the seed, and `src/shared/packages/` stays on local-recipes (cutover.md:35). "Built here" and later in foundry needs a mode: moved as code, or rebuilt.

Change: add both as open questions.

##### S12. Other files state as settled what the Dream leaves open

- `docs/dreams/README.md:228` lists the scaffold, check, refresh procedure, catalog, watch and proof as the product; DREAM:179-182 leaves the contents open.
- TICKET:581 says "an independent, reusable package". The operator said "product". DREAM leaves the form open.
- ST/prd-pyforge-steward-2026-07-25/prd-pyforge-steward-2026-07-25.md:4123 and the spine section (architecture-...:2900) say the unit's own PRD and spine "will hold" requirements and decisions; DREAM:197-198 calls those documents "default, not a ruling".

Change: TICKET:581 "product" for "package"; PRD:4123 the same; README "would hold, if the lead's default stands"; cascades "would hold".

#### Notes

- N1. DREAM:196 (question 10) asks which harnesses; ruling 1 names GitHub Copilot and Devin. Say they are in.
- N2. Ruling 10 says "eventually" and "monorepo"; DREAM:154-155 and TICKET:581 drop both.
- N3. "knowledge packs" has several senses: the product (`pyforge-knowledge-packs`, TICKET:581), the things it makes, the estate's first plan, and the planned registry `docs/governance/pyforge-knowledge-packs.toml` (scribe AD-10). "tool" means both the product and the library a pack describes, twice in one title (DREAM:2, 29, 138, 146). Call the product "the product" and the described thing "library or tool".
- N4. An outside reader cannot follow: "python-foundry" and "the cutover" (never explained; KEDRO:23 defines "foundry", DREAM does not), "spine decision AD-10" (77, 160), "`marshal seed`" (84, 194), "a seed that copies four files" (56), "the method's personas" (159), "EGM" (71), "spikes" (77). "The knowledge-pack plan" (54) has no path.
- N5. DREAM:50 "written by hand" has no support read here.
- N6. DREAM:59-61: "more than a cleanup" sits over a quote cut just after the operator's own "this is big one time cleanup".
- N7. DREAM:197-198 default ("one independent review", no design, research or stress test) is narrower than the pattern ruling 9 names.
- N8. Unlike pyforge-pipeline-workbench's registration (commit b5e1422a), TICKET `sources:` and `## References` name no pyforge-knowledge-packs Dream. The detectors read only the three rows. A team-memory rule says a new Spec unit gets a prefix row in `docs/foundry/capability-id-map.yaml`; the unit has none, and the memlog says so.

#### Checked and found true

Every double-quoted string in the Dream and in the added lines matches an operator message exactly (script; S2 is rendering only). Seven knowledge bases, 9,233 lines; two cards; the currency test's path and five pins; three scribe entries; nine capabilities and 21 entries as counts; no first-plan Story built; AD-10's contents; where AD-10 puts each tool; KEDRO question 1 asks about a tier; the target tree names both folders; FR-91 is free; the citation baseline line 655 holds capability 6 of the `fnr` prefix; the spec-surface stamp is new and empty; detectors read `owner-dream` and `fold-exemption` rows.

#### Not read or not run

No test, no detector, no `pixi` command, so the commit message's "exit 0" claims are unchecked. Not read: the body of KEDRO's PRD and spine beyond the cited lines, the first plan's Story files beyond the cited lines, scribe's and steward's memlogs beyond the cited lines, the seven knowledge bases, `CHAIN-STANDARD.md`.
