-- Create database
CREATE DATABASE taskmanager;
USE taskmanager;

-- Users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(100) NOT NULL,
    INDEX idx_username (username)
);

-- Tasks table
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    completed BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    user_id INT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Sample data
INSERT INTO users (username, email, hashed_password) VALUES 
('john_doe', 'john@example.com', '$2b$12$hashed_password_here');

INSERT INTO tasks (title, description, completed, user_id) VALUES 
('Setup Backend', 'Create FastAPI backend', TRUE, 1),
('Build Frontend', 'Create React UI', TRUE, 1),
('Database Integration', 'Connect MySQL', FALSE, 1);
