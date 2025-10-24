@echo off
echo Starting FastAPI Backend...
cd /d "C:\Users\User\OneDrive\Desktop\Hackthon\backend"
call venv\Scripts\activate
uvicorn main:app --reload
pause
