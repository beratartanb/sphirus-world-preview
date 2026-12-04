@echo off
rem kb.cmd recall|check|add|test [args] -- runs the SPHIRUS knowledge tools with an available Python (no python on PATH needed).
rem Usage (PowerShell or cmd, from the project root):  Tools\AgentKnowledge\kb.cmd recall LaunchCharacter push
setlocal
set "HERE=%~dp0"
set "PY="
if exist "C:\Program Files\Epic Games\UE_5.9\Engine\Binaries\ThirdParty\Python3\Win64\python.exe" set "PY=C:\Program Files\Epic Games\UE_5.9\Engine\Binaries\ThirdParty\Python3\Win64\python.exe"
if not defined PY if exist "C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\ThirdParty\Python3\Win64\python.exe" set "PY=C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\ThirdParty\Python3\Win64\python.exe"
if not defined PY for %%P in (python.exe py.exe) do if not defined PY for /f "delims=" %%X in ('where %%P 2^>nul') do if not defined PY set "PY=%%X"
if not defined PY (echo kb.cmd: no Python found ^(UE 5.9 engine Python expected^) & exit /b 2)
set "SCRIPT="
if /i "%~1"=="recall" set "SCRIPT=kb_recall.py"
if /i "%~1"=="check" set "SCRIPT=kb_check.py"
if /i "%~1"=="add" set "SCRIPT=kb_add.py"
if /i "%~1"=="test" set "SCRIPT=test_kb.py"
if not defined SCRIPT (echo usage: kb.cmd recall^|check^|add^|test [args] & exit /b 2)
shift
set ARGS=
:loop
if "%~1"=="" goto run
set ARGS=%ARGS% "%~1"
shift
goto loop
:run
"%PY%" "%HERE%%SCRIPT%" %ARGS%
exit /b %ERRORLEVEL%
