@echo off
setlocal enabledelayedexpansion

:: Since v7 the bmad-method npm package is built from bmad-code-org/bmad-installer.
:: Install production deps from the lockfile; no install scripts, no .bin shims.
call npm ci --omit=dev --no-fund --no-audit --ignore-scripts --no-bin-links
if errorlevel 1 exit /b 1

node "%RECIPE_DIR%\collect_licenses.mjs"
if errorlevel 1 exit /b 1

:: Ship the same file set as the npm tarball ("files" in package.json).
set "INSTALL_DIR=%PREFIX%\lib\node_modules\%PKG_NAME%"
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"
for %%D in (bin src node_modules) do (
  robocopy "%%D" "%INSTALL_DIR%\%%D" /E /NFL /NDL /NJH /NJS /NP
  if !errorlevel! geq 8 exit /b 1
)
for %%F in (modules.yaml agents.json messages.yaml package.json README.md LICENSE) do (
  copy /Y "%%F" "%INSTALL_DIR%\" >nul
  if errorlevel 1 exit /b 1
)
copy /Y "%RECIPE_DIR%\bmad-install-all.mjs" "%INSTALL_DIR%\bin\bmad-install-all.mjs" >nul
if errorlevel 1 exit /b 1

if not exist "%PREFIX%\Scripts" mkdir "%PREFIX%\Scripts"
(
  echo @echo off
  echo SET "DIR=%%~dp0.."
  echo node "%%DIR%%\lib\node_modules\bmad-method\bin\bmad-method.js" %%*
) > "%PREFIX%\Scripts\bmad-method.bat"
(
  echo @echo off
  echo SET "DIR=%%~dp0.."
  echo node "%%DIR%%\lib\node_modules\bmad-method\bin\bmad-install-all.mjs" %%*
) > "%PREFIX%\Scripts\bmad-install-all.bat"
exit /b 0
