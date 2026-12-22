@echo off
setlocal
set "REPO=https://github.com/maishou111/workbuddy-ai-lyric-skill.git"
set "DEST=%USERPROFILE%\.workbuddy\skills\ai-lyric-producer"

where git >nul 2>nul
if errorlevel 1 (
  echo [ERROR] Git is not installed.
  echo Please download ZIP from %REPO% and unpack it to:
  echo   %DEST%
  pause
  exit /b 1
)

if exist "%DEST%\.git" (
  echo [UPDATE] Updating existing skill at %DEST%
  git -C "%DEST%" pull
) else if exist "%DEST%" (
  echo [MOVE] Existing folder found without git, backing up...
  ren "%DEST%" "ai-lyric-producer.bak.%RANDOM%"
  echo [INSTALL] Cloning to %DEST%
  git clone "%REPO%" "%DEST%"
) else (
  echo [INSTALL] Cloning to %DEST%
  git clone "%REPO%" "%DEST%"
)

if errorlevel 1 (
  echo [ERROR] Install failed. Check network or GitHub access.
  pause
  exit /b 1
)

echo.
echo [OK] Skill installed/updated: %DEST%
echo Restart WorkBuddy to activate it.
pause
