@echo off
echo ========================================
echo    GuardianVoice - Dashboard
echo ========================================
echo.

REM Check if virtual environment exists and activate it
if exist "venv\" (
    call venv\Scripts\activate.bat && (
        pip install streamlit
        echo.
        echo Starting GuardianVoice Dashboard...
        echo Dashboard will open at: http://localhost:8501
        echo Press Ctrl+C to stop
        echo.
        streamlit run src\dashboard.py
    )
) else (
    echo ERROR: Virtual environment not found
    echo Please run run_guardianvoice.bat first
    pause
    exit /b 1
)

pause