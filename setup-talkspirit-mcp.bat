@echo off
setlocal
cd /d "%~dp0"

where node >nul 2>&1
if errorlevel 1 (
  echo [ERREUR] Node.js n'a pas ete trouve dans le PATH.
  echo Veuillez installer Node.js puis reessayer.
  pause
  exit /b 1
)

node scripts\setup-talkspirit-mcp.cjs %*

echo.
pause
