# Point the bmad-method installer at the skills this package ships, so
# `bmad-method install` reads them from the environment and not from GitHub.
# A value the user already set is left alone.
if (-not $Env:BMAD_INSTALLER_SOURCE_OVERRIDE) {
    $Env:BMAD_INSTALLER_SOURCE_OVERRIDE = Join-Path (Join-Path $Env:CONDA_PREFIX "share") "bmad-method-skills"
    $Env:_BMAD_METHOD_SKILLS_SET_OVERRIDE = $Env:CONDA_PREFIX
}
