@echo off
chcp 65001 >nul
title FoxHimeZero Live2D Viewer (with motions)
cd /d "%~dp0"

set PORT=8848
set URL=http://127.0.0.1:%PORT%/dsh/mori-pet/viewer/index.html

echo.
echo   ==========================================================
echo     FoxHimeZero Live2D Viewer  -  Models + 85 Motions
echo   ==========================================================
echo.
echo   URL: %URL%
echo.
echo   Left panel  : pick a model
echo   Motion panel: 8 groups / 85 motions, click to play
echo.
echo   Close this window to stop the server.
echo.

where python >nul 2>nul
if errorlevel 1 goto NOPYTHON

netstat -ano | findstr ":%PORT% " | findstr LISTENING >nul 2>nul
if not errorlevel 1 (
  echo   Port %PORT% already in use - opening browser only.
  start "" "%URL%"
  echo.
  pause
  exit /b 0
)

start "" "%URL%"
python motion_server.py

echo.
echo   Server stopped. Press any key to close.
pause >nul
exit /b 0

:NOPYTHON
echo   [ERROR] python not found in PATH.
echo   Try: python motion_server.py   (in this folder)
echo.
pause
exit /b 1
