#!/bin/bash
echo "Starting FastAPI Backend..."
cd "/mnt/c/Users/User/OneDrive/Desktop/Hackthon/backend"
source venv/bin/activate
uvicorn main:app --reload
