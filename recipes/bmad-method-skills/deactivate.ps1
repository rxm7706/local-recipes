# Undo activate.ps1, but only when this environment was the one that set the
# variable: in stacked environments the outer one may have.
if ($Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE -and ($Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE -eq $Env:CONDA_PREFIX)) {
    Remove-Item Env:BMAD_INSTALLER_SOURCE_OVERRIDE -ErrorAction SilentlyContinue
    Remove-Item Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE -ErrorAction SilentlyContinue
}
