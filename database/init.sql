-- 校园二手书交易平台数据库初始化脚本
-- MySQL 8.0+

CREATE DATABASE IF NOT EXISTS bookstore DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE bookstore;

-- 用户表
CREATE TABLE IF NOT EXISTS users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL COMMENT '用户名',
    email VARCHAR(100) UNIQUE NOT NULL COMMENT '邮箱',
    password_hash VARCHAR(255) NOT NULL COMMENT '密码哈希',
    role ENUM('student', 'admin') DEFAULT 'student' COMMENT '角色：学生/管理员',
    college VARCHAR(100) COMMENT '学院',
    major VARCHAR(100) COMMENT '专业',
    phone VARCHAR(20) COMMENT '手机号',
    avatar VARCHAR(255) COMMENT '头像URL',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role (role)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- 书籍表
CREATE TABLE IF NOT EXISTS books (
    id INT PRIMARY KEY AUTO_INCREMENT,
    isbn VARCHAR(20) NOT NULL COMMENT 'ISBN',
    title VARCHAR(200) NOT NULL COMMENT '标题',
    author VARCHAR(100) NOT NULL COMMENT '作者',
    publisher VARCHAR(100) COMMENT '出版社',
    edition VARCHAR(20) COMMENT '版次',
    price DECIMAL(10, 2) NOT NULL COMMENT '价格',
    condition_level INT DEFAULT 5 COMMENT '成色（1-10）',
    stock INT DEFAULT 1 COMMENT '库存',
    cover_image VARCHAR(255) COMMENT '封面图片URL',
    description TEXT COMMENT '描述',
    tags VARCHAR(200) COMMENT '专业标签（逗号分隔）',
    college VARCHAR(100) COMMENT '适用学院',
    major VARCHAR(100) COMMENT '适用专业',
    user_id INT NOT NULL COMMENT '发布者ID',
    status ENUM('pending', 'approved', 'rejected', 'sold_out', 'offline') DEFAULT 'pending' COMMENT '状态',
    view_cnt INT DEFAULT 0 COMMENT '浏览量',
    sale_cnt INT DEFAULT 0 COMMENT '销量',
    favorite_cnt INT DEFAULT 0 COMMENT '收藏数',
    score DECIMAL(10, 2) DEFAULT 0 COMMENT '热卖指数',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_isbn (isbn),
    INDEX idx_title (title),
    INDEX idx_author (author),
    INDEX idx_user_id (user_id),
    INDEX idx_status (status),
    INDEX idx_score (score DESC),
    FULLTEXT INDEX ft_search (title, author, isbn, tags)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='书籍表';

-- 订单表
CREATE TABLE IF NOT EXISTS orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    order_no VARCHAR(50) UNIQUE NOT NULL COMMENT '订单号',
    buyer_id INT NOT NULL COMMENT '买家ID',
    seller_id INT NOT NULL COMMENT '卖家ID',
    book_id INT NOT NULL COMMENT '书籍ID',
    quantity INT DEFAULT 1 COMMENT '数量',
    total_price DECIMAL(10, 2) NOT NULL COMMENT '总价',
    status ENUM('pending_payment', 'paid', 'shipped', 'completed', 'cancelled', 'refunded') DEFAULT 'pending_payment' COMMENT '订单状态',
    shipping_address TEXT COMMENT '收货地址',
    payment_method VARCHAR(50) COMMENT '支付方式',
    payment_time TIMESTAMP NULL COMMENT '支付时间',
    ship_time TIMESTAMP NULL COMMENT '发货时间',
    complete_time TIMESTAMP NULL COMMENT '完成时间',
    rating INT COMMENT '评分（1-5）',
    review TEXT COMMENT '评价',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (buyer_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (seller_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE,
    INDEX idx_order_no (order_no),
    INDEX idx_buyer_id (buyer_id),
    INDEX idx_seller_id (seller_id),
    INDEX idx_status (status),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单表';

-- 聊天消息表
CREATE TABLE IF NOT EXISTS messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    sender_id INT NOT NULL COMMENT '发送者ID',
    receiver_id INT NOT NULL COMMENT '接收者ID',
    order_id INT COMMENT '关联订单ID',
    content TEXT NOT NULL COMMENT '消息内容',
    is_read BOOLEAN DEFAULT FALSE COMMENT '是否已读',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE SET NULL,
    INDEX idx_sender_receiver (sender_id, receiver_id),
    INDEX idx_order_id (order_id),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='聊天消息表';

-- 收藏表
CREATE TABLE IF NOT EXISTS favorites (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL COMMENT '用户ID',
    book_id INT NOT NULL COMMENT '书籍ID',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE,
    UNIQUE KEY uk_user_book (user_id, book_id),
    INDEX idx_user_id (user_id),
    INDEX idx_book_id (book_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收藏表';

-- 系统配置表
CREATE TABLE IF NOT EXISTS config (
    id INT PRIMARY KEY AUTO_INCREMENT,
    config_key VARCHAR(50) UNIQUE NOT NULL COMMENT '配置键',
    config_value VARCHAR(255) NOT NULL COMMENT '配置值',
    description VARCHAR(255) COMMENT '描述',
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='系统配置表';

-- 插入默认配置（热卖指数权重）
INSERT INTO config (config_key, config_value, description) VALUES
('hot_score_alpha', '0.3', '热卖指数权重：浏览量'),
('hot_score_beta', '0.5', '热卖指数权重：销量'),
('hot_score_gamma', '0.2', '热卖指数权重：收藏数')
ON DUPLICATE KEY UPDATE config_value = VALUES(config_value);

-- 插入默认管理员账号（密码：admin123）
-- 实际使用时请修改密码
INSERT INTO users (username, email, password_hash, role) VALUES
('admin', 'admin@example.com', 'pbkdf2:sha256:260000$xxxxxxxxxxxxxxxx$xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx', 'admin')
ON DUPLICATE KEY UPDATE username = username;

-- 创建触发器：自动更新书籍热卖指数
DELIMITER //
CREATE TRIGGER update_book_score AFTER UPDATE ON books
FOR EACH ROW
BEGIN
    DECLARE alpha DECIMAL(5,2);
    DECLARE beta DECIMAL(5,2);
    DECLARE gamma DECIMAL(5,2);
    
    SELECT CAST(config_value AS DECIMAL(5,2)) INTO alpha FROM config WHERE config_key = 'hot_score_alpha';
    SELECT CAST(config_value AS DECIMAL(5,2)) INTO beta FROM config WHERE config_key = 'hot_score_beta';
    SELECT CAST(config_value AS DECIMAL(5,2)) INTO gamma FROM config WHERE config_key = 'hot_score_gamma';
    
    SET NEW.score = COALESCE(alpha, 0.3) * NEW.view_cnt + 
                    COALESCE(beta, 0.5) * NEW.sale_cnt + 
                    COALESCE(gamma, 0.2) * NEW.favorite_cnt;
END//
DELIMITER ;

