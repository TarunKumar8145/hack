# Task Manager - Hackathon Project

## Tech Stack
- **Frontend:** React
- **Backend:** FastAPI (Python)
- **Database:** MySQL

## Setup Instructions

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

### Database Setup
Create database in MySQL:
```sql
CREATE DATABASE taskmanager;
```

## API Endpoints
- POST /auth/register - Register user
- POST /auth/login - Login user
- GET /tasks - Get tasks
- POST /tasks - Create task
- PUT /tasks/{id} - Update task
- DELETE /tasks/{id} - Delete task
