# Undo activate.sh, but only when this environment was the one that set the
# variable: in stacked environments the outer one may have.
if [ -n "${CONDA_PREFIX:-}" ] && [ "${_BMAD_METHOD_SKILLS_SET_OVERRIDE:-}" = "${CONDA_PREFIX}" ]; then
    unset BMAD_INSTALLER_SOURCE_OVERRIDE
    unset _BMAD_METHOD_SKILLS_SET_OVERRIDE
fi
