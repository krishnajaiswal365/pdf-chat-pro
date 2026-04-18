@echo off
REM Start both backend and frontend for development

echo ========================================
echo Starting PDF Chat Pro (Backend + Frontend)
echo ========================================
echo.

REM Start backend in new window
echo Starting Backend Server...
start cmd /k "cd backend && venv\Scripts\activate && python main.py"

REM Wait a moment for backend to start
timeout /t 3

REM Start frontend in new window
echo Starting Frontend Server...
start cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo Both servers are starting!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo ========================================
