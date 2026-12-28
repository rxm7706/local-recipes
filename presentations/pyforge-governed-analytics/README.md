# Governed Analytics deck (`pyforge-governed-analytics`)

The deck family for **Governed Analytics**, a product planned as a Spec unit of steward: governed notebooks, pipelines and
dashboards on a regulated estate's own OpenShift, built from locked conda-forge packages with zero Helm, and a product the
next estate can take as it is. Dream: `docs/dreams/pyforge-governed-analytics.md`.

The family is repo-first and outside the station roster, so the check holds it to the fleet's current names and its stamps.
It is not published: publishing to claude.ai is the operator's act, and no `published.json` exists until the operator
publishes and records it.

## Artifacts

| Surface | Path | Made how |
|---|---|---|
| Executive summary | `src/marp/pyforge-governed-analytics-executive-summary-2026-12-28.md` | hand-authored |
| Architecture deck | `src/marp/pyforge-governed-analytics-deck-2026-12-28.md` | hand-authored, in the six-act arc's opening three acts |
| One-page infographic: the wave road and the integration points | `src/marp/pyforge-governed-analytics-infographic-2026-12-28.md` | hand-authored |
| Infographic standalone HTML | `src/marp/pyforge-governed-analytics-infographic-standalone-2026-12-28.html` | derived: `deck-export pyforge-governed-analytics html`, with its `.stamp.json` |
| Facts ledger | `facts.yaml` | derived: `deck-facts pyforge-governed-analytics`; no surface marks a fact yet |

Not yet made: the React deck, the poster to the infographic standard, and the pptx exports. The React deck needs
`npm install`, which the planning session did not run; the poster follows once the product has tracked code to cite.
Each is the work of the first refresh run after the operator approves the plan.

## Refresh

```bash
pixi run -e pyforge-guild deck-export pyforge-governed-analytics html
pixi run -e pyforge-guild deck-currency -- --deck pyforge-governed-analytics
```
