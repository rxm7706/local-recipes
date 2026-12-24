# Point the bmad-method installer at the skills this package ships, so
# `bmad-method install` reads them from the environment and not from GitHub.
# A value the user already set is left alone.
if [ -z "${BMAD_INSTALLER_SOURCE_OVERRIDE:-}" ]; then
    export BMAD_INSTALLER_SOURCE_OVERRIDE="${CONDA_PREFIX}/share/bmad-method-skills"
    export _BMAD_METHOD_SKILLS_SET_OVERRIDE="${CONDA_PREFIX}"
fi
