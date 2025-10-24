# MySQL Setup Instructions

## 1. Start MySQL Service
```bash
# Windows
net start mysql

# Linux/Mac
sudo service mysql start
# or
sudo systemctl start mysql
```

## 2. Create Database
```sql
mysql -u root -proot
CREATE DATABASE taskmanager;
USE taskmanager;
SHOW TABLES;
```

## 3. Test Connection
```bash
cd backend
source venv/bin/activate
python ../create_db.py
```

## 4. Start Backend with MySQL
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload
```

## 5. Database Tables (Auto-created)
- `users` table: id, username, email, hashed_password
- `tasks` table: id, title, description, completed, created_at, user_id

## 6. Test API
- Visit: http://localhost:8000/docs
- Try endpoints: /auth/register, /auth/login, /tasks
