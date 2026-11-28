@echo off
setlocal
rem ---------------------------------------------------------------------
rem  Open Yergeau's Disabling Composition as a website.
rem
rem  Double-click this file. It serves this folder on a local web address
rem  and opens it in your browser. Close the black window to stop it.
rem
rem  Nothing is uploaded and nothing leaves this machine. The address only
rem  works on this computer.
rem ---------------------------------------------------------------------

cd /d "%~dp0"

rem find python: the py launcher first, then python on PATH
set PY=
where py >nul 2>&1 && set PY=py -3
if not defined PY (where python >nul 2>&1 && set PY=python)
if not defined PY (
  echo.
  echo   Python was not found on this computer.
  echo.
  echo   Install it from https://www.python.org/downloads/ and tick
  echo   "Add python.exe to PATH" during setup, then run this again.
  echo.
  pause
  exit /b 1
)

rem find a free port, starting at 8103
set PORT=
for %%p in (8103 8104 8105 8106 8107 8108) do (
  if not defined PORT (
    netstat -ano | findstr /r /c:":%%p .*LISTENING" >nul 2>&1 || set PORT=%%p
  )
)
if not defined PORT set PORT=8109

echo.
echo   Disabling Composition  -  Yergeau 2011
echo   ---------------------------------------------------------------
echo   Serving this folder at  http://localhost:%PORT%/
echo.
echo   Your browser should open in a moment.
echo   Leave this window open while you read. Close it to stop.
echo   ---------------------------------------------------------------
echo.

start "" "http://localhost:%PORT%/"
%PY% -m http.server %PORT%

endlocal
