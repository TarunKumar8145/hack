import sys
sys.path.append('./backend')

from backend.database import SessionLocal, User, Task, Base, engine
from backend.auth import get_password_hash
from datetime import datetime

# Create tables
Base.metadata.create_all(bind=engine)

# Create database session
db = SessionLocal()

print("🗄️  DATABASE STORAGE DEMONSTRATION")
print("=" * 50)

# 1. USER REGISTRATION - How user data is stored
print("\n1️⃣  USER REGISTRATION:")
print("-" * 30)

# Create a new user
new_user = User(
    username="john_doe",
    email="john@example.com", 
    hashed_password=get_password_hash("password123")
)

db.add(new_user)
db.commit()
db.refresh(new_user)

print(f"✅ User stored in 'users' table:")
print(f"   ID: {new_user.id}")
print(f"   Username: {new_user.username}")
print(f"   Email: {new_user.email}")
print(f"   Hashed Password: {new_user.hashed_password[:20]}...")

# 2. TASK CREATION - How tasks are stored
print("\n2️⃣  TASK CREATION:")
print("-" * 30)

tasks_data = [
    {"title": "Setup Backend API", "description": "Create FastAPI with authentication", "completed": True},
    {"title": "Build React Frontend", "description": "Create responsive UI components", "completed": True},
    {"title": "Database Integration", "description": "Connect MySQL database", "completed": False},
    {"title": "Deploy Application", "description": "Deploy to cloud platform", "completed": False}
]

for task_data in tasks_data:
    new_task = Task(
        title=task_data["title"],
        description=task_data["description"],
        completed=task_data["completed"],
        user_id=new_user.id,
        created_at=datetime.utcnow()
    )
    db.add(new_task)

db.commit()

print("✅ Tasks stored in 'tasks' table:")

# 3. RETRIEVE DATA - Show how data looks in database
print("\n3️⃣  DATABASE CONTENTS:")
print("-" * 30)

# Show users table
users = db.query(User).all()
print(f"\n📊 USERS TABLE ({len(users)} records):")
for user in users:
    print(f"   [{user.id}] {user.username} | {user.email}")

# Show tasks table
tasks = db.query(Task).all()
print(f"\n📊 TASKS TABLE ({len(tasks)} records):")
for task in tasks:
    status = "✅ DONE" if task.completed else "⏳ PENDING"
    print(f"   [{task.id}] {task.title}")
    print(f"       Description: {task.description}")
    print(f"       Status: {status}")
    print(f"       User ID: {task.user_id}")
    print(f"       Created: {task.created_at}")
    print()

# 4. UPDATE OPERATION - Mark task as complete
print("4️⃣  UPDATE OPERATION:")
print("-" * 30)

task_to_update = db.query(Task).filter(Task.title == "Database Integration").first()
if task_to_update:
    print(f"Before: {task_to_update.title} - Completed: {task_to_update.completed}")
    
    task_to_update.completed = True
    db.commit()
    
    print(f"After:  {task_to_update.title} - Completed: {task_to_update.completed}")

# 5. RELATIONSHIPS - Show user-task relationship
print("\n5️⃣  USER-TASK RELATIONSHIPS:")
print("-" * 30)

user_tasks = db.query(Task).filter(Task.user_id == new_user.id).all()
print(f"User '{new_user.username}' has {len(user_tasks)} tasks:")
for task in user_tasks:
    status = "✅" if task.completed else "⏳"
    print(f"   {status} {task.title}")

# 6. SQL EQUIVALENT - Show what happens behind the scenes
print("\n6️⃣  SQL OPERATIONS BEHIND THE SCENES:")
print("-" * 30)

print("🔍 When you register a user:")
print("   INSERT INTO users (username, email, hashed_password)")
print("   VALUES ('john_doe', 'john@example.com', '$2b$12$...')")

print("\n🔍 When you create a task:")
print("   INSERT INTO tasks (title, description, completed, user_id, created_at)")
print("   VALUES ('Setup Backend', 'Create FastAPI...', FALSE, 1, '2024-10-24 17:36:00')")

print("\n🔍 When you get user's tasks:")
print("   SELECT * FROM tasks WHERE user_id = 1")

print("\n🔍 When you update a task:")
print("   UPDATE tasks SET completed = TRUE WHERE id = 3")

print("\n🔍 When you delete a task:")
print("   DELETE FROM tasks WHERE id = 4")

# Close database connection
db.close()

print("\n" + "=" * 50)
print("✅ Database demonstration complete!")
print("💾 All data is now stored in MySQL database")
