@echo off
echo ============================================================
echo NeuroHire AI - PowerPoint Presentation Generator
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed
    echo Please install Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [INFO] Installing python-pptx library...
pip install python-pptx

echo.
echo [INFO] Generating PowerPoint presentation...
echo.

python generate_ppt.py

echo.
echo ============================================================
echo.

if exist NeuroHire_AI_Presentation.pptx (
    echo [SUCCESS] Presentation created successfully!
    echo.
    echo File: NeuroHire_AI_Presentation.pptx
    echo.
    echo Opening presentation...
    start NeuroHire_AI_Presentation.pptx
) else (
    echo [ERROR] Failed to create presentation
)

echo.
pause
