#!/usr/bin/env bash
set -euxo pipefail

if [ ! -d "skills" ]; then
    echo "ERROR: skills/ directory not found in SRC_DIR: $(pwd)" >&2
    ls -la
    exit 1
fi

SHARE="${PREFIX}/share/bmad-method-skills"
mkdir -p "${SHARE}"
# skills/<module>/<skill>/ is what `npx skills add` installs; the rest of the
# repo (docs-site, evals, tests, tools) is upstream development tooling.
cp -r skills "${SHARE}/"
cp CHANGELOG.md LICENSE README.md TRADEMARK.md "${SHARE}/"

mkdir -p "${PREFIX}/bin"
cp "${RECIPE_DIR}/bmad_method_skills_install.py" "${PREFIX}/bin/bmad-method-skills-install"
chmod +x "${PREFIX}/bin/bmad-method-skills-install"

# Windows entry point, emitted from this same noarch build. A .bat is just
# text, so one artifact serves every platform. %~dp0 resolves at runtime to
# <prefix>\Scripts\, so no build-time prefix is baked in.
mkdir -p "${PREFIX}/Scripts"
cp "${RECIPE_DIR}/bmad_method_skills_install.py" "${PREFIX}/Scripts/bmad-method-skills-install-script.py"
printf '@"%%~dp0..\\python.exe" "%%~dp0bmad-method-skills-install-script.py" %%*\r\n' \
    > "${PREFIX}/Scripts/bmad-method-skills-install.bat"
