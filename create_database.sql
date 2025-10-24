-- Run these commands in MySQL Workbench or command line:

-- 1. Create the database
CREATE DATABASE taskmanager;

-- 2. Use the database
USE taskmanager;

-- 3. Create users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(100) NOT NULL,
    INDEX idx_username (username)
);

-- 4. Create tasks table
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    completed BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 5. Verify tables were created
SHOW TABLES;

-- 6. Check table structure
DESCRIBE users;
DESCRIBE tasks;
