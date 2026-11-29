#!/usr/bin/env bash
# commit_v2.1.sh — move the v2.0 + audit + WASM side docs into archive/2026-04-19/
# and commit the consolidated Sentinel Build Spec v2.1.
#
# Safe to re-run: `git mv` is a no-op if the source is already gone.
# Run from repo root.

set -euo pipefail

ARCHIVE_DIR="archive/2026-04-19"
mkdir -p "$ARCHIVE_DIR"

# --- Move side documents into the archive -----------------------------------
move_if_exists() {
  local src="$1"
  local dst="$ARCHIVE_DIR/$(basename "$src")"
  if [[ -f "$src" ]]; then
    git mv "$src" "$dst"
    echo "  moved  $src -> $dst"
  elif [[ -f "$dst" ]]; then
    echo "  ok     $dst (already archived)"
  else
    echo "  warn   $src missing (and not already in archive)"
  fi
}

echo "==> Moving side documents into $ARCHIVE_DIR/"
move_if_exists "Sentinel-Build-Spec-v2026-04-19-1.md"
move_if_exists "Sentinel-License-Airgap-Audit-v2026-04-19-1.md"
move_if_exists "Sentinel-WASM-Analysis-v2026-04-19-1.md"
move_if_exists "Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md"
move_if_exists "Sentinel-WASM-Airgap-Install-v2026-04-19-1.md"

# --- Stage the new deliverables --------------------------------------------
echo "==> Staging new deliverables"
git add \
  Sentinel-Build-Spec-vlatest.md \
  "$ARCHIVE_DIR/ARCHIVE_INDEX.md" \
  Sentinel-Stakeholder-Deck-v2026-04-19-2.html \
  Sentinel-Engineering-Deck-v2026-04-19-2.html \
  deck-stage.js \
  COMMIT_MSG.txt \
  PR_BODY.md \
  scripts/commit_v2.1.sh

# --- Sanity check: grep for retired component references in the new spec ---
echo "==> Sanity check: retired component references in new spec body"
RETIRED_HITS=$(grep -niE 'litellm|langfuse|\bminio\b|\bkuzu\b|\bgrafana\b|\bloki\b|\btempo\b' \
  Sentinel-Build-Spec-vlatest.md \
  | grep -viE 'retired|replaces|archived|previously|was\b|superseded|audit|changelog|ADR-' \
  || true)
if [[ -n "$RETIRED_HITS" ]]; then
  echo "WARNING — retired components mentioned outside retirement context:"
  echo "$RETIRED_HITS"
  echo "Review before committing."
else
  echo "  clean"
fi

# --- Commit -----------------------------------------------------------------
echo "==> Committing"
git commit -F COMMIT_MSG.txt
echo "==> Done. Push with: git push origin HEAD"
