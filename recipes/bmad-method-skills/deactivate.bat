@REM Undo activate.bat, but only when it was the one that set the variable.
@if not defined _BMAD_METHOD_SKILLS_SET_OVERRIDE goto :eof
@set "BMAD_INSTALLER_SOURCE_OVERRIDE="
@set "_BMAD_METHOD_SKILLS_SET_OVERRIDE="
