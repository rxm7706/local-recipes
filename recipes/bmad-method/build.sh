#!/bin/bash
set -euxo pipefail

# Since v7 the bmad-method npm package is built from bmad-code-org/bmad-installer.
# Install production deps from the lockfile; no install scripts, and no
# node_modules/.bin symlinks (the CLI resolves `skills` through require).
npm ci --omit=dev --no-fund --no-audit --ignore-scripts --no-bin-links

node "${RECIPE_DIR}/collect_licenses.mjs"

# Ship the same file set as the npm tarball ("files" in package.json).
INSTALL_DIR="${PREFIX}/lib/node_modules/${PKG_NAME}"
mkdir -p "${INSTALL_DIR}"
cp -R bin src node_modules modules.yaml agents.json messages.yaml \
      package.json README.md LICENSE "${INSTALL_DIR}/"
cp "${RECIPE_DIR}/bmad-install-all.mjs" "${INSTALL_DIR}/bin/bmad-install-all.mjs"

mkdir -p "${PREFIX}/bin"
cat > "${PREFIX}/bin/bmad-method" << 'WRAPPER'
#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec node "${SCRIPT_DIR}/../lib/node_modules/bmad-method/bin/bmad-method.js" "$@"
WRAPPER
chmod +x "${PREFIX}/bin/bmad-method"

cat > "${PREFIX}/bin/bmad-install-all" << 'WRAPPER'
#!/usr/bin/env bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec node "${SCRIPT_DIR}/../lib/node_modules/bmad-method/bin/bmad-install-all.mjs" "$@"
WRAPPER
chmod +x "${PREFIX}/bin/bmad-install-all"

# Windows entry point, emitted from this SAME noarch build. The recipe is
# noarch: generic and this repo builds a noarch recipe on the native platform
# only, so without this the locally built artifact has no Windows entry point.
# A .bat is just text; %~dp0 resolves at RUNTIME to <prefix>\Scripts\, so no
# build-time prefix is baked in. Same body as the feedstock's build.bat writes.
mkdir -p "${PREFIX}/Scripts"
printf '@echo off\r\nSET "DIR=%%~dp0.."\r\nnode "%%DIR%%\\lib\\node_modules\\bmad-method\\bin\\bmad-method.js" %%*\r\n' \
    > "${PREFIX}/Scripts/bmad-method.bat"
printf '@echo off\r\nSET "DIR=%%~dp0.."\r\nnode "%%DIR%%\\lib\\node_modules\\bmad-method\\bin\\bmad-install-all.mjs" %%*\r\n' \
    > "${PREFIX}/Scripts/bmad-install-all.bat"
