# Undo activate.ps1, but only when it was the one that set the variable.
if ($Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE) {
    Remove-Item Env:BMAD_INSTALLER_SOURCE_OVERRIDE -ErrorAction SilentlyContinue
    Remove-Item Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE -ErrorAction SilentlyContinue
}
