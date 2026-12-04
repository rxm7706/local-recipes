#!/usr/bin/env bash
# verify-env: confirm the shell runs inside the recipe factory's `cfe` pixi env and its recipe
# factory answers (steward Story 100.4's recipe-factory smoke; the pixi task named this
# script before it existed, so verify-env exited 127). Steward Story 159.4 moved the factory
# from `local-recipes` (now the operator's personal lab) to `cfe`, which carries no
# conda_smithy, so the smoke asks rattler-build and the interpreter only. The file was
# scripts/ensure-local-recipes-env.sh until then.
set -euo pipefail

if [ "${PIXI_ENVIRONMENT_NAME:-}" != "cfe" ]; then
  echo "verify-env: not inside the cfe env (PIXI_ENVIRONMENT_NAME=${PIXI_ENVIRONMENT_NAME:-unset}); run: pixi run -e cfe verify-env" >&2
  exit 1
fi

rattler-build --version
python -c "import sys; print('python', sys.version.split()[0])"
echo "verify-env: ok -- cfe env at ${CONDA_PREFIX:-?}"
