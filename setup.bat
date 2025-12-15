@echo off
echo ==========================================
echo Wayber Reddit Poster - Setup Script
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo Step 1: Installing Python dependencies...
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Setting up environment file...
echo.
if not exist .env (
    copy .env.example .env
    echo Created .env file from template
    echo.
    echo IMPORTANT: You need to edit .env and add your API credentials!
    echo.
    echo Required credentials:
    echo   - Reddit API (client_id, client_secret, username, password)
    echo   - Anthropic API key
    echo   - (Optional) News API key
    echo.
    echo Please edit .env now before continuing.
    pause
) else (
    echo .env file already exists
)

echo.
echo Step 3: Testing configuration...
echo.
python config.py
if errorlevel 1 (
    echo.
    echo ERROR: Configuration is incomplete
    echo Please edit .env and add all required credentials
    pause
    exit /b 1
)

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo Next steps:
echo   1. Run 'python reddit_poster.py' to make a post manually
echo   2. Run 'python run_scheduler.py' to start the continuous scheduler
echo   3. Or set up Windows Task Scheduler (see README.md)
echo.
pause
