@echo off
setlocal
set "ROOT=%~dp0"
set "PY="

where py >nul 2>nul
if %ERRORLEVEL% EQU 0 set "PY=py"
if not defined PY (
  where python >nul 2>nul
  if %ERRORLEVEL% EQU 0 set "PY=python"
)

if not defined PY (
  echo Python was not found. Install Python 3.11+ and try again.
  pause
  exit /b 1
)

echo Starting Campaign Budget Pilot from:
echo %ROOT%
echo.

start "Campaign Budget Pilot API" /D "%ROOT%" cmd /k "%PY% code\app_backend.py --host 127.0.0.1 --port 8765"
timeout /t 2 /nobreak >nul

start "Campaign Budget Pilot UI" /D "%ROOT%ui-templates" cmd /k "%PY% -m http.server 8770 --bind 127.0.0.1"
timeout /t 2 /nobreak >nul

start "" "http://127.0.0.1:8770/07-dribbble-connected.html"

echo API:  http://127.0.0.1:8765/health
echo UI:   http://127.0.0.1:8770/07-dribbble-connected.html
echo Demo: http://127.0.0.1:8770/06-api-connected.html
echo.
echo Close the two "Campaign Budget Pilot" command windows to stop the servers.

if /I "%~1"=="NO_PAUSE" goto :done
pause

:done
endlocal
