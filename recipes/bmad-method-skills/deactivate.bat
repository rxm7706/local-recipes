@REM Undo activate.bat, but only when this environment was the one that set the
@REM variable: in stacked environments the outer one may have.
@if not defined _BMAD_METHOD_SKILLS_SET_OVERRIDE goto :eof
@if /i not "%_BMAD_METHOD_SKILLS_SET_OVERRIDE%"=="%CONDA_PREFIX%" goto :eof
@set "BMAD_INSTALLER_SOURCE_OVERRIDE="
@set "_BMAD_METHOD_SKILLS_SET_OVERRIDE="
