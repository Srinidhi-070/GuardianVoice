@echo off
echo ========================================
echo    GuardianVoice - AI Scam Detection
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment and setup
echo Setting up GuardianVoice...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)
echo Installing dependencies...
pip install -r requirements.txt

echo Checking required models...
echo Whisper and spaCy models will be downloaded automatically when needed

if not exist "models\classifier\tfidf_logreg.joblib" (
    echo Training classifier model...
    python src\trainer.py
)

echo.
echo Starting GuardianVoice Audio Monitor and Dashboard...
echo.

REM Start audio monitoring in new terminal
start "GuardianVoice Monitor" cmd /k "cd /d %cd% && call venv\Scripts\activate.bat && python src\run_guardian.py"

REM Wait 3 seconds then start dashboard in another terminal
timeout /t 3 /nobreak >nul
start "GuardianVoice Dashboard" cmd /k "cd /d %cd% && call venv\Scripts\activate.bat && streamlit run src\dashboard.py"

echo Both terminals started successfully!
echo - Audio Monitor: Real-time scam detection
echo - Dashboard: http://localhost:8501
echo.
echo Press any key to exit this setup window...
pause >nul