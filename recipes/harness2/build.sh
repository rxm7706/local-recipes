#!/usr/bin/env bash
# Build harness2 as a conda package.
#
# Strategy:
#   1. pip install the package unmodified -- source.patches already applied
#      the sys.prefix-based THIRD_PARTY/DEPENDENCIES resolution (see
#      patches/0001-*.patch) before this script runs, so this installs the
#      harness2 library and its 7 CLI entry points exactly as upstream's
#      pyproject.toml declares them.
#   2. Vendor third_party/ (the benchmark runner overlays, compatibility
#      patches, and their licenses) under $PREFIX/share/harness2/third_party.
#      harness2-setup reads these through config.THIRD_PARTY, which the
#      patch points at this exact path -- no activate.d/deactivate.d hook
#      needed, since sys.prefix already is this environment's PREFIX for
#      every console script this package installs.
#
# dependencies/ is NOT vendored here: harness2-setup still clones, patches,
# and overlays it live, exactly as upstream. The patch only moves
# where DEPENDENCIES defaults to i.e., $PREFIX/share/harness2/dependencies
# instead of the invoking shell's cwd -- so repeated `harness2-setup` runs
# reuse the same pinned checkout instead of re-cloning it.
set -euo pipefail

echo ">> installing harness2"
${PYTHON} -m pip install . -vv

echo ">> vendoring third_party/ under \$PREFIX/share/harness2"
SHARE_DIR="${PREFIX}/share/harness2"
mkdir -p "${SHARE_DIR}"
cp -R third_party "${SHARE_DIR}/third_party"
