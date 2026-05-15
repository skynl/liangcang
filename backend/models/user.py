from utils.db import db
import hashlib

class User:
    @staticmethod
    def find_by_phone(phone):
        """根据手机号查找用户"""
        sql = "SELECT * FROM users WHERE phone = %s"
        return db.execute_query(sql, (phone,), fetch_one=True)
    
    @staticmethod
    def find_by_id(user_id):
        """根据ID查找用户"""
        sql = "SELECT user_id, username, phone, email, avatar, created_at FROM users WHERE user_id = %s"
        return db.execute_query(sql, (user_id,), fetch_one=True)
    
    @staticmethod
    def find_by_login(username, password):
        """根据用户名/手机号/邮箱和密码查找用户"""
        md5_password = hashlib.md5(password.encode()).hexdigest()
        sql = """
            SELECT * FROM users 
            WHERE (phone = %s OR username = %s OR email = %s) 
            AND password = %s
        """
        return db.execute_query(sql, (username, username, username, md5_password), fetch_one=True)
    
    @staticmethod
    def create(phone, password, username=None):
        """创建用户"""
        md5_password = hashlib.md5(password.encode()).hexdigest()
        if not username:
            username = phone
        sql = """
            INSERT INTO users (phone, password, username, created_at) 
            VALUES (%s, %s, %s, NOW()) RETURNING user_id
        """
        return db.execute_insert(sql, (phone, md5_password, username))
    
    @staticmethod
    def update_password(user_id, new_password):
        """更新密码"""
        md5_password = hashlib.md5(new_password.encode()).hexdigest()
        sql = "UPDATE users SET password = %s, updated_at = NOW() WHERE user_id = %s"
        return db.execute_update(sql, (md5_password, user_id))
    
    @staticmethod
    def update_info(user_id, **kwargs):
        """更新用户信息"""
        allowed_fields = ['username', 'email', 'avatar']
        updates = []
        values = []
        for key, value in kwargs.items():
            if key in allowed_fields:
                updates.append(f"{key} = %s")
                values.append(value)
        
        if not updates:
            return 0
        
        values.append(user_id)
        sql = f"UPDATE users SET {', '.join(updates)}, updated_at = NOW() WHERE user_id = %s"
        return db.execute_update(sql, tuple(values))
