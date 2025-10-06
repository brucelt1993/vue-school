-- 数学口算练习生成器数据库初始化脚本
-- 创建数据库
CREATE DATABASE IF NOT EXISTS mathdb;

\c mathdb;

-- 用户表
CREATE TABLE IF NOT EXISTS users (
    id BIGSERIAL PRIMARY KEY,
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(255) UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    nickname VARCHAR(100),
    avatar_url VARCHAR(500),
    user_type VARCHAR(20) NOT NULL DEFAULT 'parent',
    membership_type VARCHAR(20) NOT NULL DEFAULT 'free',
    membership_expires_at TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login_at TIMESTAMP
);

-- 索引
CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_membership ON users(membership_type, membership_expires_at);

-- 子账号表
CREATE TABLE IF NOT EXISTS children (
    id BIGSERIAL PRIMARY KEY,
    parent_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    avatar_url VARCHAR(500),
    grade VARCHAR(20) NOT NULL,
    birth_date DATE,
    gender VARCHAR(10),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_children_parent ON children(parent_id);
CREATE INDEX idx_children_grade ON children(grade);

-- 练习记录表
CREATE TABLE IF NOT EXISTS practices (
    id BIGSERIAL PRIMARY KEY,
    child_id BIGINT NOT NULL REFERENCES children(id) ON DELETE CASCADE,
    practice_type VARCHAR(50) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    operation_type VARCHAR(50) NOT NULL,
    number_range VARCHAR(20) NOT NULL,
    total_questions INT NOT NULL,
    correct_count INT NOT NULL DEFAULT 0,
    wrong_count INT NOT NULL DEFAULT 0,
    accuracy_rate DECIMAL(5,2),
    duration_seconds INT,
    avg_time_per_question DECIMAL(10,2),
    is_completed BOOLEAN DEFAULT FALSE,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_practices_child ON practices(child_id);
CREATE INDEX idx_practices_completed ON practices(child_id, is_completed, created_at DESC);
CREATE INDEX idx_practices_type ON practices(child_id, practice_type);

-- 答题记录表
CREATE TABLE IF NOT EXISTS answers (
    id BIGSERIAL PRIMARY KEY,
    practice_id BIGINT NOT NULL REFERENCES practices(id) ON DELETE CASCADE,
    question_index INT NOT NULL,
    question_content TEXT NOT NULL,
    correct_answer VARCHAR(100) NOT NULL,
    user_answer VARCHAR(100),
    is_correct BOOLEAN,
    time_spent_seconds INT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_answers_practice ON answers(practice_id);
CREATE INDEX idx_answers_correct ON answers(practice_id, is_correct);

-- 错题本表
CREATE TABLE IF NOT EXISTS wrong_questions (
    id BIGSERIAL PRIMARY KEY,
    child_id BIGINT NOT NULL REFERENCES children(id) ON DELETE CASCADE,
    question_content TEXT NOT NULL,
    correct_answer VARCHAR(100) NOT NULL,
    operation_type VARCHAR(50) NOT NULL,
    difficulty_level VARCHAR(20),
    wrong_count INT NOT NULL DEFAULT 1,
    last_wrong_answer VARCHAR(100),
    last_wrong_at TIMESTAMP NOT NULL,
    is_mastered BOOLEAN DEFAULT FALSE,
    mastered_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_wrong_child ON wrong_questions(child_id);
CREATE INDEX idx_wrong_mastered ON wrong_questions(child_id, is_mastered);
CREATE INDEX idx_wrong_operation ON wrong_questions(child_id, operation_type);

-- 班级表
CREATE TABLE IF NOT EXISTS classes (
    id BIGSERIAL PRIMARY KEY,
    teacher_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    class_name VARCHAR(100) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    school_name VARCHAR(200),
    description TEXT,
    student_count INT NOT NULL DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_classes_teacher ON classes(teacher_id);

-- 班级成员表
CREATE TABLE IF NOT EXISTS class_members (
    id BIGSERIAL PRIMARY KEY,
    class_id BIGINT NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    child_id BIGINT NOT NULL REFERENCES children(id) ON DELETE CASCADE,
    joined_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(class_id, child_id)
);

CREATE INDEX idx_class_members_class ON class_members(class_id);
CREATE INDEX idx_class_members_child ON class_members(child_id);

-- 作业表
CREATE TABLE IF NOT EXISTS assignments (
    id BIGSERIAL PRIMARY KEY,
    class_id BIGINT NOT NULL REFERENCES classes(id) ON DELETE CASCADE,
    teacher_id BIGINT NOT NULL REFERENCES users(id),
    title VARCHAR(200) NOT NULL,
    description TEXT,
    question_config TEXT NOT NULL,
    total_questions INT NOT NULL,
    deadline TIMESTAMP,
    is_published BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_assignments_class ON assignments(class_id);
CREATE INDEX idx_assignments_deadline ON assignments(class_id, deadline);

-- 作业提交记录表
CREATE TABLE IF NOT EXISTS assignment_submissions (
    id BIGSERIAL PRIMARY KEY,
    assignment_id BIGINT NOT NULL REFERENCES assignments(id) ON DELETE CASCADE,
    child_id BIGINT NOT NULL REFERENCES children(id) ON DELETE CASCADE,
    practice_id BIGINT REFERENCES practices(id),
    score DECIMAL(5,2),
    is_submitted BOOLEAN DEFAULT FALSE,
    submitted_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(assignment_id, child_id)
);

CREATE INDEX idx_submissions_assignment ON assignment_submissions(assignment_id);
CREATE INDEX idx_submissions_child ON assignment_submissions(child_id);

-- 插入测试数据 (可选)
-- INSERT INTO users (phone, email, password_hash, nickname, user_type)
-- VALUES ('13800138000', 'test@example.com', '$2b$12$...', '测试用户', 'parent');

COMMENT ON TABLE users IS '用户表';
COMMENT ON TABLE children IS '子账号表';
COMMENT ON TABLE practices IS '练习记录表';
COMMENT ON TABLE answers IS '答题记录表';
COMMENT ON TABLE wrong_questions IS '错题本表';
COMMENT ON TABLE classes IS '班级表';
COMMENT ON TABLE class_members IS '班级成员表';
COMMENT ON TABLE assignments IS '作业表';
COMMENT ON TABLE assignment_submissions IS '作业提交记录表';