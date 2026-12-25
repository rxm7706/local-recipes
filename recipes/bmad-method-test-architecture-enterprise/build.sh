#!/usr/bin/env bash
set -euxo pipefail

# Since 4.0.0 the module ships skills/ (agent, workflows and the bmod-tea module
# record) beside cli/; 1.x shipped src/agents and src/workflows.
if [ ! -d "skills" ] || [ ! -f "package.json" ]; then
    echo "ERROR: skills/ or package.json not found in SRC_DIR: $(pwd)" >&2
    ls -la
    exit 1
fi

# lib/node_modules is where npm puts a global package. tea-evaluate loads the
# eval-quality package, and Node finds it only in a node_modules folder above.
INSTALL_DIR="${PREFIX}/lib/node_modules/bmad-method-test-architecture-enterprise"
mkdir -p "${INSTALL_DIR}"

# Mirror package.json "files" (skills, cli, .claude-plugin, README.md, LICENSE,
# minus skills/*/.memlog.md and skills/*/.analysis/), plus package.json: the CLIs
# read ../../package.json and ../../skills relative to cli/lib/.
cp -r skills cli .claude-plugin README.md LICENSE package.json "${INSTALL_DIR}/"
find "${INSTALL_DIR}/skills" -name .memlog.md -type f -delete
find "${INSTALL_DIR}/skills" -name .analysis -type d -prune -exec rm -rf {} +

# Production dependencies only, from the lockfile, with no .bin symlinks (CFE G6:
# a noarch artifact carries no symlinks), then the license of each of them.
npm ci --omit=dev --no-fund --no-audit --ignore-scripts --no-bin-links
node "${RECIPE_DIR}/collect_licenses.mjs"
cp -r node_modules "${INSTALL_DIR}/"
find "${INSTALL_DIR}/node_modules" -type d -name .bin -prune -exec rm -rf {} +

mkdir -p "${PREFIX}/bin" "${PREFIX}/Scripts"
cp "${RECIPE_DIR}/bmad_tea_install.py" "${PREFIX}/bin/bmad-tea-install"
chmod +x "${PREFIX}/bin/bmad-tea-install"

# Windows entry points, emitted from this SAME noarch build (CFE G116). A .bat is
# just text, so ONE artifact serves every platform. %~dp0 resolves at RUNTIME to
# <prefix>\Scripts\, so nothing bakes a build-time prefix into the package.
cp "${RECIPE_DIR}/bmad_tea_install.py" "${PREFIX}/Scripts/bmad-tea-install-script.py"
printf '@"%%~dp0..\\python.exe" "%%~dp0bmad-tea-install-script.py" %%*\r\n' \
    > "${PREFIX}/Scripts/bmad-tea-install.bat"

# One dirname-relative sh wrapper and one .bat shim per upstream bin entry, read
# from package.json "bin" itself so the list cannot drift from it (CFE G110:
# 1.27.2 shipped 10 bins, 4.10.3 ships 20). The recipe's tests smoke-test each.
node -e 'const b=require("./package.json").bin; for (const [n,t] of Object.entries(b)) console.log(n+" "+t.replace(/^cli\//,""))' \
    > bins.txt
test "$(wc -l < bins.txt)" -gt 0
while read -r bin_name target; do
    test -f "cli/${target}"
    cat > "${PREFIX}/bin/${bin_name}" <<EOF
#!/usr/bin/env bash
HERE="\$(cd "\$(dirname "\${BASH_SOURCE[0]}")" && pwd)"
exec node "\${HERE}/../lib/node_modules/bmad-method-test-architecture-enterprise/cli/${target}" "\$@"
EOF
    chmod +x "${PREFIX}/bin/${bin_name}"
    printf '@node "%%~dp0..\\lib\\node_modules\\bmad-method-test-architecture-enterprise\\cli\\%s" %%*\r\n' \
        "${target}" > "${PREFIX}/Scripts/${bin_name}.bat"
done < bins.txt
