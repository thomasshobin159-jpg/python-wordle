@echo off
title Building Wordle Executable

echo ==========================================
echo Building Wordle Standalone Executable
echo ==========================================

REM Change to script folder
cd /d "%~dp0"

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed.
    pause
    exit /b 1
)

REM Install/upgrade PyInstaller
python -m pip install --upgrade pyinstaller

REM Remove previous builds
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist wordle.spec del /q wordle.spec

REM Build single EXE
python -m PyInstaller ^
    --onefile ^
    --console ^
    --name ChristmasWordle ^
    wordle.py

echo.
echo ==========================================
echo Build Complete
echo ==========================================
echo EXE Location:
echo %CD%\dist\ChristmasWordle.exe
echo.

pause