---
sources:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/suite.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-bmad-suite-is-wielded-by-the-fleet/tickets/story-herald-s-manticore-studio-has-a-root-and-a-prove-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-renders-announces-and-slides-with-the-sui/tickets/story-the-first-station-video-renders-from-herald-s-st-plan.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py
  - docs/governance/bmad-module-set.toml
  - presentations/pyforge-warden/src/marp/warden-deck-narration-2026-07-31.md
verified: 2026-12-26
---

# Herald's manticore studio

Use the lock's `bmad-method` installer and the Skills CLI it carries to set up Herald's video studio, Manticore (`bmad-code-org/bmad-manticore`), in a studio root outside this repository. Manticore is adopted for one purpose: turning a station deck's speaker notes into a rendered `.mp4`.

## When to Use This

- You are setting up a machine that will render a station video.
- The `## bmad-manticore` block of `steward suite pipeline-truth` reads `studio-module | unwired` and you want it wired.
- You are re-running the install to pick up a newer manticore. Read the caution below first.

## When to Skip This

Skip it on a machine that never renders video. One other thing reads it: steward's live suite checks the adoption register's `wired` row against this install on any machine where `CI` is unset ([How to run and read the pre-push preflight](run-and-read-pr-preflight.md)). Otherwise nothing from it is provisioned into this repository's `.agents/skills/`, `_bmad/` or `_bmad-output/`.

:::caution[An upgrade can cost the studio its work]
Manticore's own README treats the upgrade to 3.0 as a reinstall: it tells the reader to back up anything custom they want to keep, then to remove the studio's `_bmad/` and `_bmad-output/` folders and reinstall. The first holds the studio's settings and the second its output, so copy both out of the studio before you move it to another manticore, and compare them after the install. This was read on 2026-09-06, and again on 2026-12-24 in the README of 3.1.0.dev0 (commit `c9bcf759`).
:::

:::note[Prerequisites]
- The `pyforge-guild` pixi environment, installed from this repository's lock. Its `bmad-method` is 7.3.0 (`pixi run -e pyforge-guild bmad-method --version`).
- `uv`, `node` and `git` on `PATH` on the studio machine.
- `ffmpeg`, for the render only. The install does not need it. `ffmpeg` is in no pixi environment and `pixi.toml` does not declare it, so install it yourself on the machine that renders.
- Network access to GitHub: the Skills CLI fetches `bmad-code-org/bmad-manticore`, and `bmad-method install` fetches the BMad modules.
:::

## Steps

### 1. Choose the studio root

The studio root is declared once per machine by `$PYFORGE_STUDIO_ROOT`; unset or empty, it is `~/pyforge-studio`. Steward's probe reads the same variable and the same default, so install where the probe will look. The root is a plain directory with its own `_bmad` tree, outside this repository's git tree.

### 2. Install the BMad core into the studio

From the repository root:

```bash
pixi run -e pyforge-guild bmad-method install --directory "$HOME/pyforge-studio" --modules core-tools#v7.3.0 --yes --tools claude-code
```

If you set `$PYFORGE_STUDIO_ROOT`, pass that path to `--directory` instead. `v7.3.0` is the `ref` of the row `core-tools` in `docs/governance/bmad-module-set.toml`; without a ref, the installer takes the module from the default branch of its repository. Pass the ids of the coding agents you use to `--tools`; `pixi run -e pyforge-guild bmad-method install --list-tools` prints them. The command runs without prompts and exits `0`. It installs the `core-tools` module, which carries the `bmad` skill, and it does not create `_bmad/`: its closing line says to start your coding agent in the studio root and say `bmad setup`.

:::caution
Use the installer the lock carries, as shown. The Node package-runner form of the same command is an ad hoc install, and this repository's session hook denies it.
:::

### 3. Add the manticore skills with the Skills CLI

The Skills CLI is the copy the lock's `bmad-method` carries. Run it from the studio root with the Guild environment's `node`; `REPO_ROOT` is this repository's root:

```bash
cd "$HOME/pyforge-studio"
"$REPO_ROOT/.pixi/envs/pyforge-guild/bin/node" \
  "$REPO_ROOT/.pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs" \
  add https://github.com/bmad-code-org/bmad-manticore -s '*' -a claude-code -y
```

Name the same coding agents you passed to `--tools` after `-a`. The command runs without prompts, copies the fifteen `mc-*` skills into each agent's skills folder (`.claude/skills/` for `claude-code`) and writes `skills-lock.json` in the studio root. That file records each skill's source, `bmad-code-org/bmad-manticore`, and the commit it came from.

### 4. Set up `_bmad/`

Start your coding agent in the studio root and say `bmad setup`, as the installer's closing line says. The `bmad` skill's setup script sets up and repairs `{project-root}/_bmad`. Steward reads the studio as wired only once `_bmad/` exists.

Then say `set up manticore`. The `mc-setup` skill checks for `_bmad/config.toml`, `_bmad/scripts/resolve_config.py` and `_bmad/custom/` first, writes the studio config every other `mc-*` skill reads and fails closed without, and needs `uv`.

### 5. Check that it worked

```bash
ls -d "$HOME"/pyforge-studio/.claude/skills/mc-*
ls -d "$HOME"/pyforge-studio/_bmad
pixi run -e pyforge-guild pyforge steward suite pipeline-truth
```

The first command lists fifteen `mc-*` directories. In the third, the `## bmad-manticore` block reads `wired:            studio-module | wired`.

Steward reads "wired" when the studio root has a `_bmad/` directory and at least one `mc-*` directory in `.agents/skills/`, `.claude/skills/` or `.devin/skills/` (`probe_wired` in `suite.py`); either one missing reads `unwired`. Run `pipeline-truth` without `--baseline`: that flag replays a recorded matrix, and on 2026-11-18 it still printed `unwired` for a studio the live probe read as wired.

### 6. Install `ffmpeg` before you render

The render step needs `ffmpeg` on `PATH`. Install it yourself on the machine that renders.

## What You Get

After steps 2 and 3 the studio root holds:

- `.claude/skills/`, holding the fifteen manticore skills below beside the `core-tools` skills, `bmad` among them.
- `skills-lock.json`, the install record for the manticore skills: one entry per skill with its source and commit.

```
mc-agent  mc-assets  mc-audio      mc-beats    mc-braindump
mc-cut    mc-graphics mc-new       mc-outline  mc-package
mc-pipeline mc-retro  mc-script    mc-setup    mc-stream-pack
```

Step 4 adds `_bmad/`.

:::caution[Unpinned]
The module installs from the `main` branch of its repository. Re-running the command later can install a different manticore; `skills-lock.json` names the commit you got. The conda package of the same name (`recipes/bmad-manticore`) is a separate path with its own recipe version; no environment of this repository installs it (steward Story 173.2).
:::

## A worked render

One station deck has been rendered end to end: the figures below are from the operator's Linux workstation on 2026-09-07 (herald Story 18.1), and can be checked only on that machine, against the real file with `ffprobe`. They show what each stage does and where it can stop.

The pipeline ran end to end on project `warden-never-false-green` (format `voiceover-explainer`), narrating the Warden deck's speaker notes as they stood on that date, `presentations/pyforge-warden/src/marp/warden-deck-narration-2026-07-31.md`; the file has been edited since, so the figures below are the render's, not the current text's. `ffmpeg` was supplied on that machine by hand.

| Stage | What happened |
| --- | --- |
| Narration | No human recorded, so `mc-audio`'s `kokoro-local` lane synthesized 512.23s (voice `af_heart`, speed 1.0). Its audio venv is several GB: torch, `diffusers==0.31.0`, `transformers==4.43.4`, `kokoro-onnx==0.5.0`. |
| Video stream | `mc-cut`'s `preflight.py` requires a video stream and has no audio-only lane. The narration was muxed onto a plain brand-canvas base video (`color=c=0xf3f2f2`). |
| Cutplan | Transcribed with `onnx-asr`. `verify_transcript.py` failed once on a 3.18s dropped phrase, fixed by re-transcribing that region. 149 silence trims were applied and 4 candidates rejected. |
| Beats | 16 beats, each anchor derived from the transcript through the EDL. `verify_anchors.py` failed once on an anchor astride a trim boundary, fixed by choosing another anchor word. |
| Final | 16 graphics rendered as HTML/SVG comps with Playwright and Chromium. A frame-quantization rounding bug added 0.93s over 150 segments; it was fixed before the final render. |

The result was `renders/final.mp4`: h264 1920x1080 at 30 fps with aac 48 kHz stereo, 473.40s, 16,643,022 bytes, loudness normalized from -20.6 LUFS to the -14.0 LUFS target. The 39s between the narration and the render is the 149 silence trims.

All four gates (outline, cutplan, beats, final) were approved by the operating agent, because no human creator was present. That is a limit of this walkthrough: a production render should have a person approve at least the cutplan gate and the final gate.
