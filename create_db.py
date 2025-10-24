import pymysql

# Create database connection
try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='root'
    )
    
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS taskmanager")
    print("✅ Database 'taskmanager' created successfully!")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("Make sure MySQL is running and credentials are correct")
