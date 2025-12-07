CREATE DATABASE IF NOT EXISTS research_db CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci;

USE research_db;

-- 部门
CREATE TABLE department (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(128) NOT NULL UNIQUE,
  code VARCHAR(64),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 角色与权限
CREATE TABLE role (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(64) NOT NULL UNIQUE,
  description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE permission (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(128) NOT NULL,
  code VARCHAR(128) NOT NULL UNIQUE,
  description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE role_permission (
  role_id INT NOT NULL,
  permission_id INT NOT NULL,
  PRIMARY KEY(role_id, permission_id),
  FOREIGN KEY (role_id) REFERENCES role(id) ON DELETE CASCADE,
  FOREIGN KEY (permission_id) REFERENCES permission(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 用户与角色关联
CREATE TABLE user (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(128) NOT NULL UNIQUE,
  full_name VARCHAR(128),
  email VARCHAR(255) UNIQUE,
  hashed_password VARCHAR(255) NOT NULL,
  is_active TINYINT(1) DEFAULT 1,
  department_id INT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (department_id) REFERENCES department(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE user_role (
  user_id INT NOT NULL,
  role_id INT NOT NULL,
  PRIMARY KEY (user_id, role_id),
  FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE,
  FOREIGN KEY (role_id) REFERENCES role(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 项目管理
CREATE TABLE project (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  category VARCHAR(100),
  department_id INT,
  leader_id INT,
  start_date DATE,
  end_date DATE,
  status VARCHAR(50) DEFAULT 'draft',
  summary TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (department_id) REFERENCES department(id),
  FOREIGN KEY (leader_id) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_member (
  id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  user_id INT NOT NULL,
  role VARCHAR(64),
  FOREIGN KEY (project_id) REFERENCES project(id) ON DELETE CASCADE,
  FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_fund (
  id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  total_amount DECIMAL(14,2) DEFAULT 0,
  currency VARCHAR(16) DEFAULT 'CNY',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (project_id) REFERENCES project(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_fund_detail (
  id INT AUTO_INCREMENT PRIMARY KEY,
  fund_id INT NOT NULL,
  amount DECIMAL(14,2) NOT NULL,
  use_purpose VARCHAR(255),
  occurred_at DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (fund_id) REFERENCES project_fund(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_contract (
  id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  contract_no VARCHAR(128),
  contract_file VARCHAR(512),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (project_id) REFERENCES project(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_review (
  id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  review_type VARCHAR(64),
  reviewer VARCHAR(128),
  result TEXT,
  reviewed_at DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (project_id) REFERENCES project(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE project_attachment (
  id INT AUTO_INCREMENT PRIMARY KEY,
  project_id INT NOT NULL,
  file_path VARCHAR(512),
  file_name VARCHAR(255),
  uploaded_by INT,
  uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (project_id) REFERENCES project(id) ON DELETE CASCADE,
  FOREIGN KEY (uploaded_by) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 成果管理
CREATE TABLE paper (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(512) NOT NULL,
  journal VARCHAR(255),
  publish_date DATE,
  doi VARCHAR(128),
  corresponding_author_id INT,
  abstract TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (corresponding_author_id) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE paper_author (
  paper_id INT NOT NULL,
  user_id INT NOT NULL,
  author_order INT DEFAULT 0,
  PRIMARY KEY (paper_id, user_id),
  FOREIGN KEY (paper_id) REFERENCES paper(id) ON DELETE CASCADE,
  FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE patent (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(512) NOT NULL,
  patent_no VARCHAR(128),
  inventors TEXT,
  apply_date DATE,
  status VARCHAR(128),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE software_copyright (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(255),
  reg_no VARCHAR(128),
  author VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE achievement_attachment (
  id INT AUTO_INCREMENT PRIMARY KEY,
  achievement_type VARCHAR(64),
  achievement_id INT,
  file_path VARCHAR(512),
  file_name VARCHAR(255),
  uploaded_by INT,
  uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 科技奖励申报模块
CREATE TABLE award_apply (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255),
  apply_year INT,
  apply_unit VARCHAR(255),
  status VARCHAR(64),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE award_apply_member (
  id INT AUTO_INCREMENT PRIMARY KEY,
  award_apply_id INT,
  user_id INT,
  role VARCHAR(64),
  FOREIGN KEY (award_apply_id) REFERENCES award_apply(id) ON DELETE CASCADE,
  FOREIGN KEY (user_id) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE award_apply_material (
  id INT AUTO_INCREMENT PRIMARY KEY,
  award_apply_id INT,
  file_path VARCHAR(512),
  file_name VARCHAR(255),
  uploaded_by INT,
  uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (award_apply_id) REFERENCES award_apply(id) ON DELETE CASCADE,
  FOREIGN KEY (uploaded_by) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE award_review (
  id INT AUTO_INCREMENT PRIMARY KEY,
  award_apply_id INT,
  reviewer VARCHAR(255),
  score DECIMAL(5,2),
  comment TEXT,
  reviewed_at DATE,
  FOREIGN KEY (award_apply_id) REFERENCES award_apply(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 日志表
CREATE TABLE login_log (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  ip VARCHAR(64),
  user_agent VARCHAR(512),
  login_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE operation_log (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  action VARCHAR(128),
  detail TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES user(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
