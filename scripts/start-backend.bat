@echo off
echo Starting Backend (FastAPI)...
cd backend
call uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000