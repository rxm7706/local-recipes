## Title

Close staged-recipes PRs #33977 and #33978 (lfx-arxiv, lfx-docling bundles), which the langflow feedstock replaces

## Body

`langflow-feedstock` publishes the lfx-arxiv and lfx-docling bundles. The operator's staged-recipes PRs **#33977** (`lfx-arxiv`) and **#33978** (`lfx-docling`) duplicate those packages: close each with a short comment pointing at the feedstock packages.

## Reproduce or evidence

- mason Story 25.15 deferred row — five duplicate langflow-suite directories retire into `recipes/langflow`

## Local workaround

Work proceeds from `recipes/langflow` and the feedstock; no need to merge the staged-recipes PRs.

## What resolution unblocks here

Retire registry item `staged-recipes-lfx-bundles-superseded` after the operator closes both PRs (kind `pr-close`).
