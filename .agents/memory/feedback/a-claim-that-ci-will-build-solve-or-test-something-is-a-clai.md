---
name: "a-claim-that-ci-will-build-solve-or-test-something-is-a-clai"
description: "Before writing that a CI lane will run for a change, read the workflow's on: block and the PR's own checks"
metadata:
  type: feedback
---

A claim that CI will build, solve or test something is a claim about a trigger and about a job's steps, and only the workflow files and the pull request's own runs can back it. Before a PR text, a spec or a ledger line says a lane runs for a change, read that workflow's `on:` block and its path filters; once CI has reported, find the job among the pull request's checks (`gh pr view N --json statusCheckRollup`) before the claim is repeated anywhere. The opposite claim, that no job does a thing, needs more: a job's name does not list its steps, so search every workflow for the command, and for the pixi task behind it, and read the steps of the jobs that ran.

**Why:** on 2026-12-06 a text said CI's recipe lanes would build a changed recipe, when the recipe build workflows start by hand only; the first correction then said no pull-request job builds any recipe, when one job's step runs a smoke build of another recipe. Both were written from memory of the workflows' names.
