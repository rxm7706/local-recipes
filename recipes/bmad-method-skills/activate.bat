@REM Point the bmad-method installer at the skills this package ships, so
@REM `bmad-method install` reads them from the environment and not from GitHub.
@REM A value the user already set is left alone.
@if defined BMAD_INSTALLER_SOURCE_OVERRIDE goto :eof
@set "BMAD_INSTALLER_SOURCE_OVERRIDE=%CONDA_PREFIX%\share\bmad-method-skills"
@set "_BMAD_METHOD_SKILLS_SET_OVERRIDE=%CONDA_PREFIX%"
