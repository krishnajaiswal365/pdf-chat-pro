@echo off
REM Colors are not available in Windows batch, so we'll use simple output

echo ========================================
echo PDF Chat Pro - Setup
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed. Please install Python 3.8 or higher.
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Node.js is not installed. Please install Node.js 16 or higher.
    exit /b 1
)

REM Setup backend
echo.
echo Setting up backend...
cd backend

REM Create virtual environment
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing backend dependencies...
pip install -r requirements.txt

cd ..

REM Setup frontend
echo.
echo Setting up frontend...
cd frontend

if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install
)

cd ..

echo.
echo ========================================
echo Setup complete!
echo Next steps:
echo 1. Backend:  cd backend && venv\Scripts\activate && python main.py
echo 2. Frontend: cd frontend && npm run dev
echo ========================================
