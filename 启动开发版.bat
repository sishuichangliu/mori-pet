@echo off
chcp 936 >nul
cd /d "%~dp0"
set ELECTRON_RUN_AS_NODE=
if not exist "node_modules\electron\dist\electron.exe" (
  echo [ERROR] 没找到 Electron，请先在项目目录执行: npm install
  pause
  exit /b 1
)
start "" "node_modules\electron\dist\electron.exe" . --no-sandbox
