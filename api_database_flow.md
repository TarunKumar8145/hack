# 🔄 API ↔ Database Flow

## 📊 Database Tables

### USERS Table
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(100) NOT NULL
);
```

### TASKS Table
```sql
CREATE TABLE tasks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    completed BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## 🔗 API Endpoints → Database Operations

### 1. POST /auth/register
**Frontend Request:**
```json
{
    "username": "john_doe",
    "email": "john@example.com", 
    "password": "password123"
}
```

**Backend Process:**
```python
# 1. Hash password
hashed_password = get_password_hash("password123")

# 2. Create user object
db_user = User(
    username="john_doe",
    email="john@example.com", 
    hashed_password="$2b$12$hashed..."
)

# 3. Save to database
db.add(db_user)
db.commit()
```

**SQL Generated:**
```sql
INSERT INTO users (username, email, hashed_password) 
VALUES ('john_doe', 'john@example.com', '$2b$12$hashed...');
```

**Database Result:**
```
users table:
[1] | john_doe | john@example.com | $2b$12$hashed...
```

### 2. POST /auth/login
**Frontend Request:**
```json
{
    "username": "john_doe",
    "password": "password123"
}
```

**Backend Process:**
```python
# 1. Find user
db_user = db.query(User).filter(User.username == "john_doe").first()

# 2. Verify password
verify_password("password123", db_user.hashed_password)

# 3. Create JWT token
access_token = create_access_token(data={"sub": "john_doe", "user_id": 1})
```

**SQL Generated:**
```sql
SELECT * FROM users WHERE username = 'john_doe' LIMIT 1;
```

### 3. POST /tasks
**Frontend Request:**
```json
{
    "title": "Setup Backend API",
    "description": "Create FastAPI with authentication"
}
```

**Backend Process:**
```python
# 1. Create task object
db_task = Task(
    title="Setup Backend API",
    description="Create FastAPI with authentication",
    completed=False,
    user_id=1,
    created_at=datetime.utcnow()
)

# 2. Save to database
db.add(db_task)
db.commit()
db.refresh(db_task)
```

**SQL Generated:**
```sql
INSERT INTO tasks (title, description, completed, user_id, created_at) 
VALUES ('Setup Backend API', 'Create FastAPI...', FALSE, 1, '2024-10-24 17:30:00');
```

**Database Result:**
```
tasks table:
[1] | Setup Backend API | Create FastAPI... | FALSE | 2024-10-24 17:30:00 | 1
```

### 4. GET /tasks
**Frontend Request:**
```
GET /tasks
```

**Backend Process:**
```python
# Get all tasks for user
tasks = db.query(Task).filter(Task.user_id == current_user_id).all()
```

**SQL Generated:**
```sql
SELECT * FROM tasks WHERE user_id = 1;
```

**Response:**
```json
[
    {
        "id": 1,
        "title": "Setup Backend API",
        "description": "Create FastAPI with authentication",
        "completed": false,
        "created_at": "2024-10-24T17:30:00",
        "user_id": 1
    },
    {
        "id": 2,
        "title": "Build React Frontend", 
        "description": "Create responsive UI",
        "completed": true,
        "created_at": "2024-10-24T17:31:00",
        "user_id": 1
    }
]
```

### 5. PUT /tasks/{id}
**Frontend Request:**
```json
PUT /tasks/1
{
    "completed": true
}
```

**Backend Process:**
```python
# 1. Find task
db_task = db.query(Task).filter(Task.id == 1).first()

# 2. Update task
db_task.completed = True

# 3. Save changes
db.commit()
```

**SQL Generated:**
```sql
SELECT * FROM tasks WHERE id = 1 LIMIT 1;
UPDATE tasks SET completed = TRUE WHERE id = 1;
```

**Database Result:**
```
tasks table (updated):
[1] | Setup Backend API | Create FastAPI... | TRUE | 2024-10-24 17:30:00 | 1
```

### 6. DELETE /tasks/{id}
**Frontend Request:**
```
DELETE /tasks/1
```

**Backend Process:**
```python
# 1. Find task
db_task = db.query(Task).filter(Task.id == 1).first()

# 2. Delete task
db.delete(db_task)
db.commit()
```

**SQL Generated:**
```sql
SELECT * FROM tasks WHERE id = 1 LIMIT 1;
DELETE FROM tasks WHERE id = 1;
```

**Database Result:**
```
tasks table (task removed):
[2] | Build React Frontend | Create responsive UI | TRUE | 2024-10-24 17:31:00 | 1
[3] | Database Setup | Connect MySQL | FALSE | 2024-10-24 17:32:00 | 1
```

## 🔐 Security & Relationships

### User-Task Relationship
- Each task has a `user_id` foreign key
- Users can only see/modify their own tasks
- JWT token contains user information for authorization

### Data Validation
- SQLAlchemy models enforce data types
- Unique constraints on username/email
- Password hashing for security
- Automatic timestamps

## 💾 Data Persistence
- All data stored permanently in MySQL
- Transactions ensure data consistency
- Foreign key constraints maintain relationships
- Indexes on username for fast lookups
