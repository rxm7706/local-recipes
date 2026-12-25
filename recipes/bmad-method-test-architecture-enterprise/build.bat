@echo off
setlocal enabledelayedexpansion

rem The recipe is noarch: generic and its build.sh emits the Windows entry points
rem (CFE G116), so this script runs only where a Windows host builds the recipe.
rem It writes the same files as build.sh, with the same runtime-relative shims.
if not exist "skills" (
    echo ERROR: skills\ directory not found in SRC_DIR: %CD%
    dir
    exit /b 1
)

set "INSTALL_DIR=%PREFIX%\lib\node_modules\bmad-method-test-architecture-enterprise"
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
for %%D in (skills cli .claude-plugin) do (
  robocopy "%%D" "%INSTALL_DIR%\%%D" /E /XF .memlog.md /XD .analysis /NFL /NDL /NJH /NJS /NP
  if !errorlevel! geq 8 exit /b 1
)
for %%F in (README.md LICENSE package.json) do (
  copy /Y "%%F" "%INSTALL_DIR%\" >nul
  if errorlevel 1 exit /b 1
)

call npm ci --omit=dev --no-fund --no-audit --ignore-scripts --no-bin-links
if errorlevel 1 exit /b 1
node "%RECIPE_DIR%\collect_licenses.mjs"
if errorlevel 1 exit /b 1
robocopy node_modules "%INSTALL_DIR%\node_modules" /E /XD .bin /NFL /NDL /NJH /NJS /NP
if !errorlevel! geq 8 exit /b 1

if not exist "%PREFIX%\Scripts" mkdir "%PREFIX%\Scripts"
copy /Y "%RECIPE_DIR%\bmad_tea_install.py" "%PREFIX%\Scripts\bmad-tea-install-script.py" >nul
if errorlevel 1 exit /b 1
> "%PREFIX%\Scripts\bmad-tea-install.bat" echo @"%%~dp0..\python.exe" "%%~dp0bmad-tea-install-script.py" %%*

rem One .bat shim per upstream bin entry, read from package.json "bin" (CFE G110).
node -e "const b=require('./package.json').bin; for (const [n,t] of Object.entries(b)) console.log(n+' '+t.replace(/^cli\//,''))" > bins.txt
if errorlevel 1 exit /b 1
for /f "usebackq tokens=1,2" %%A in ("bins.txt") do (
  > "%PREFIX%\Scripts\%%A.bat" echo @node "%%~dp0..\lib\node_modules\bmad-method-test-architecture-enterprise\cli\%%B" %%*
)

exit /b 0
