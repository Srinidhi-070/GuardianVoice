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

REM Activate virtual environment and run everything in that context
echo Activating virtual environment...
call venv\Scripts\activate.bat && (
    echo Installing dependencies...
    pip install -r requirements.txt
    
    echo Checking required models...
    python -c "import whisper; whisper.load_model('base')" 2>nul || (
        echo Downloading Whisper model...
        python -c "import whisper; whisper.load_model('base')"
    )
    
    python -c "import spacy; spacy.load('en_core_web_sm')" 2>nul || (
        echo Downloading spaCy model...
        python -c "import spacy; spacy.cli.download('en_core_web_sm')"
    )
    
    if not exist "models\classifier\tfidf_logreg.joblib" (
        echo Training classifier model...
        python src\trainer.py
    )
    
    echo.
    echo ========================================
    echo Starting GuardianVoice monitoring...
    echo Press Ctrl+C to stop
    echo ========================================
    echo.
    
    python src\run_guardian.py
)

pause