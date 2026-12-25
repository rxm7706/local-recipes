@echo off
setlocal enabledelayedexpansion

rem The recipe is noarch: generic and its build.sh emits the Windows files, so this
rem script runs only where a Windows host builds the recipe. It writes the same
rem Windows files as build.sh.
if not exist "skills" (
    echo ERROR: skills\ directory not found in SRC_DIR: %CD%
    dir
    exit /b 1
)

set "SHARE=%PREFIX%\share\bmad-method-skills"
robocopy skills "%SHARE%\skills" /E /NFL /NDL /NJH /NJS /NP
if !errorlevel! geq 8 exit /b 1
for %%F in (CHANGELOG.md LICENSE README.md TRADEMARK.md) do (
  copy /Y "%%F" "%SHARE%\" >nul
  if errorlevel 1 exit /b 1
)

if not exist "%PREFIX%\Scripts" mkdir "%PREFIX%\Scripts"
copy /Y "%RECIPE_DIR%\bmad_method_skills_install.py" "%PREFIX%\Scripts\bmad-method-skills-install-script.py" >nul
if errorlevel 1 exit /b 1
> "%PREFIX%\Scripts\bmad-method-skills-install.bat" echo @"%%~dp0..\python.exe" "%%~dp0bmad-method-skills-install-script.py" %%*

for %%K in (activate deactivate) do (
  if not exist "%PREFIX%\etc\conda\%%K.d" mkdir "%PREFIX%\etc\conda\%%K.d"
  for %%E in (sh ps1 bat) do (
    copy /Y "%RECIPE_DIR%\%%K.%%E" "%PREFIX%\etc\conda\%%K.d\bmad-method-skills_%%K.%%E" >nul
    if errorlevel 1 exit /b 1
  )
)

exit /b 0
