-- Connect to MySQL and run these commands to see your data:

-- 1. Show databases
SHOW DATABASES;

-- 2. Use taskmanager database
USE taskmanager;

-- 3. Show tables
SHOW TABLES;

-- 4. See users data
SELECT * FROM users;

-- 5. See tasks data  
SELECT * FROM tasks;

-- 6. See data size
SELECT 
    table_name,
    table_rows,
    data_length,
    index_length,
    (data_length + index_length) as total_size
FROM information_schema.tables 
WHERE table_schema = 'taskmanager';
