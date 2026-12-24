# Undo activate.sh, but only when it was the one that set the variable.
if [ -n "${_BMAD_METHOD_SKILLS_SET_OVERRIDE:-}" ]; then
    unset BMAD_INSTALLER_SOURCE_OVERRIDE
    unset _BMAD_METHOD_SKILLS_SET_OVERRIDE
fi
