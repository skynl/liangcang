-- 良仓电商网站数据库结构
-- PostgreSQL

-- 创建数据库
-- CREATE DATABASE liangcang WITH ENCODING = 'UTF8';

-- 用户表
CREATE TABLE IF NOT EXISTS users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    phone VARCHAR(20) UNIQUE,
    email VARCHAR(100),
    password VARCHAR(32) NOT NULL,
    avatar VARCHAR(255) DEFAULT '',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 商品分类表
CREATE TABLE IF NOT EXISTS categories (
    cat_id SERIAL PRIMARY KEY,
    cat_name VARCHAR(50) NOT NULL,
    cat_icon VARCHAR(255) DEFAULT '',
    parent_id INTEGER DEFAULT 0,
    sort_order INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 商品表
CREATE TABLE IF NOT EXISTS goods (
    goods_id SERIAL PRIMARY KEY,
    goods_name VARCHAR(200) NOT NULL,
    goods_desc TEXT,
    goods_thumb VARCHAR(255) DEFAULT '',
    goods_img VARCHAR(255) DEFAULT '',
    price DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    market_price DECIMAL(10, 2) DEFAULT 0.00,
    stock INTEGER DEFAULT 0,
    cat_id INTEGER REFERENCES categories(cat_id),
    brand_name VARCHAR(100) DEFAULT '',
    brand_logo VARCHAR(255) DEFAULT '',
    is_hot BOOLEAN DEFAULT FALSE,
    is_new BOOLEAN DEFAULT FALSE,
    is_sale BOOLEAN DEFAULT FALSE,
    sale_price DECIMAL(10, 2) DEFAULT 0.00,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 轮播图表
CREATE TABLE IF NOT EXISTS banners (
    banner_id SERIAL PRIMARY KEY,
    banner_name VARCHAR(100) DEFAULT '',
    goods_thumb VARCHAR(255) NOT NULL,
    goods_img VARCHAR(255) DEFAULT '',
    link_url VARCHAR(255) DEFAULT '',
    sort_order INTEGER DEFAULT 0,
    is_show BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 购物车表
CREATE TABLE IF NOT EXISTS cart (
    cart_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    goods_id INTEGER NOT NULL REFERENCES goods(goods_id),
    quantity INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, goods_id)
);

-- 插入分类数据
INSERT INTO categories (cat_name, cat_icon, parent_id, sort_order) VALUES
('家居', 'images/jiaju.png', 0, 1),
('文具', 'images/jiaju.png', 0, 2),
('数码', 'images/jiaju.png', 0, 3),
('玩乐', 'images/jiaju.png', 0, 4),
('餐厨', 'images/jiaju.png', 0, 5),
('美食', 'images/jiaju.png', 0, 6),
('服装', 'images/jiaju.png', 0, 7),
('鞋包', 'images/jiaju.png', 0, 8),
('配饰', 'images/jiaju.png', 0, 9),
('美护', 'images/jiaju.png', 0, 10),
('出行', 'images/jiaju.png', 0, 11),
('图书', 'images/jiaju.png', 0, 12),
('艺术', 'images/jiaju.png', 0, 13),
('水具', 'images/jiaju.png', 0, 14),
('运动', 'images/jiaju.png', 0, 15);

-- 插入轮播图数据
INSERT INTO banners (banner_name, goods_thumb, link_url, sort_order) VALUES
('banner1', 'images/top-banner.png', '', 1),
('banner2', 'images/top-banner2.jpg', '', 2),
('banner3', 'images/top-banner3.jpg', '', 3),
('banner4', 'images/top-banner4.jpg', '', 4);

-- 插入商品数据
INSERT INTO goods (goods_name, goods_desc, goods_thumb, price, market_price, stock, cat_id, brand_name, brand_logo, is_hot, is_sale, sale_price) VALUES
('渐变极光牛皮包', '采用进口头层牛皮，柔软有肉感，超薄如软', 'images/sp1.jpg', 1152.00, 1380.00, 100, 8, 'FOSTYLE', 'images/sp1-dianjia.jpg', TRUE, TRUE, 1152.00),
('黄铜十字台灯', '专属你的痕迹，分享自然、手工、传承、有趣的生活选择', 'sd-images/sp1.jpg', 599.00, 720.00, 50, 1, '年轮公园', 'sd-images/nlgy.jpg', TRUE, FALSE, 0.00),
('军工级数据线', '苹果安卓高速充电，坚固耐用，数据线采用了防弹级别的高强度材质', 'sd-images/sp2.jpg', 199.00, 259.00, 200, 3, 'ZUS', 'sd-images/ZUS.jpg', FALSE, TRUE, 199.00),
('白色几何陶瓷花瓶V4', '手工打造，精致富有艺术感，设计与美相结合的产物', 'sd-images/sp3.jpg', 3250.00, 3800.00, 20, 1, 'Linck', 'sd-images/LINCK.jpg', FALSE, FALSE, 0.00);

-- 创建索引
CREATE INDEX IF NOT EXISTS idx_goods_cat_id ON goods(cat_id);
CREATE INDEX IF NOT EXISTS idx_cart_user_id ON cart(user_id);
CREATE INDEX IF NOT EXISTS idx_users_phone ON users(phone);
