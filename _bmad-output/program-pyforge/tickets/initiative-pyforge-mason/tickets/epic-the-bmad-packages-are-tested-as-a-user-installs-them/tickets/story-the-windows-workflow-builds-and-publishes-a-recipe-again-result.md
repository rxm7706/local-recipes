---
title: "the Windows workflow builds and publishes a recipe again"
ticket: 6
status: built
baseline_revision: "07f065241"
---

# 56.6 result

MASON-CAP-18. Minted 2027-01-02 on the operator's ask of that date (the mason Dream's entry).

## What changed

- `.github/workflows/test-windows.yml` tells git to accept names with a colon, and checks out `recipes/` and `.ci_support/` only.
- A dispatch that names a channel writes that channel after conda-forge in the build's `channel_sources`.
- `docs/how-to/github-actions-recipe-ci.md` says so.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 checkout | red: run 53260317032 on main stops at the checkout with "invalid path". Green: run 53261229192 builds `espeak-ng` from a branch that holds the same names. |
| MASON-CAP-18 no channel | run 53261229192 named no channel; its variant table says `channel_sources` is `conda-forge`. |
| MASON-CAP-18 channel | run 53262263497 named SelfExplainML: `channel_sources` is `conda-forge` and then the channel, `phonemizer` 3.4.0 build 1 finds `espeak-ng` there, passes its tests and is uploaded. Run 53261835742 uploaded `espeak-ng` 1.52.0 for Windows before it. |

## Measured

- **From the public channels alone**, run 53262682897: on `win-64` and `linux-64` the narration script of bmad-manticore 4.0.0 speaks,
  and its transcription script gives the sentence back. On `osx-arm64` the narration speaks; the transcript step of that job fails,
  because the test installed `onnx-asr` and the script wants `parakeet-mlx` on a Mac. Run 53259086640 has it with `parakeet-mlx`.
- **One project for three systems:** `kokoro-onnx`, `kokoro-onnx-models` and `pysoundfile` lock for `linux-64`, `osx-arm64` and
  `win-64`. Windows takes `phonemizer` build 1, the other two build 0.
- **The studio's other stages**, for the note in the recipe of `bmad-manticore`: run 53259327569 has music on `linux-64` and
  `win-64` and sound effects on `win-64` and `osx-arm64`; run 53259487291 has the transcript and the graphics on `win-64`. Sound
  effects on `linux-64` ran on a workstation.

## Review

An independent agent that did not build this, 2027-01-02, at `efbef32c6`: ACCEPT, with three low findings.

| Finding | Answer |
| --- | --- |
| The page and the Story say that a run takes dependencies from the channel; a `meta.yaml` build does not | both say `recipe.yaml` |
| `conda activate` in Git Bash does not set `ESPEAK_DATA_PATH` | said in the recipe; `kokoro-onnx` and pixi are not affected, so the published package stays |
| The activation scripts replace a value the user had set | said in the recipe |

It also noted two things that were there before. The upload step writes the channel's name into its shell text; only a person who can
dispatch a workflow reaches it, and such a person can read the token already. The recipe of `espeakng-loader` has no Windows build
step; its noarch package is built on Linux.
