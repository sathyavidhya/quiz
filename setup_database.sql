-- Run this file in MySQL Workbench or terminal:
-- mysql -u root -p < setup_database.sql

CREATE DATABASE IF NOT EXISTS quiz_db;
USE quiz_db;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    username   VARCHAR(100) NOT NULL,
    email      VARCHAR(100) NOT NULL UNIQUE,
    password   VARCHAR(256) NOT NULL,
    is_admin   TINYINT(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Questions table
CREATE TABLE IF NOT EXISTS questions (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    question_text  TEXT NOT NULL,
    option_a       VARCHAR(255) NOT NULL,
    option_b       VARCHAR(255) NOT NULL,
    option_c       VARCHAR(255) NOT NULL,
    option_d       VARCHAR(255) NOT NULL,
    correct_answer CHAR(1) NOT NULL   -- 'A', 'B', 'C', or 'D'
);

-- Results table
CREATE TABLE IF NOT EXISTS results (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    user_id    INT NOT NULL,
    score      INT NOT NULL,
    total      INT NOT NULL,
    taken_at   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Admin account (password: admin123)
INSERT INTO users (username, email, password, is_admin)
VALUES ('Admin', 'admin@quiz.com',
        SHA2('admin123', 256), 1)
ON DUPLICATE KEY UPDATE username=username;

-- Sample questions
INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_answer) VALUES
('What does HTML stand for?',
 'Hyper Text Markup Language', 'High Text Machine Language',
 'Hyper Tabular Markup Language', 'None of the above', 'A'),

('Which language runs in a web browser?',
 'PHP', 'Python', 'JavaScript', 'Java', 'C'),

('What does CSS stand for?',
 'Computer Style Sheets', 'Cascading Style Sheets',
 'Creative Style Sheets', 'Colorful Style Sheets', 'B'),

('Which tag creates a hyperlink in HTML?',
 '<link>', '<a>', '<href>', '<url>', 'B'),

('Which of these is a Python web framework?',
 'Django', 'Laravel', 'Spring', 'Rails', 'A');
