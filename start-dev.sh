#!/bin/bash

# Start both backend and frontend for development

echo "========================================"
echo "Starting PDF Chat Pro (Backend + Frontend)"
echo "========================================"
echo ""

# Start backend in background
echo "Starting Backend Server..."
cd backend
source venv/bin/activate
python main.py &
BACKEND_PID=$!

# Wait a moment for backend to start
sleep 3

# Start frontend in new terminal (macOS)
if [[ "$OSTYPE" == "darwin"* ]]; then
    open -a Terminal frontend/
fi

# Or just run it in the same terminal (Linux)
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    cd ../frontend
    npm run dev &
fi

echo ""
echo "========================================"
echo "Both servers are starting!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:3000"
echo "========================================"

wait
