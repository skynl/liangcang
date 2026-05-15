import psycopg2
from psycopg2.extras import RealDictCursor
from config import config

class Database:
    def __init__(self):
        self.config = config['default'].DB_CONFIG
    
    def get_connection(self):
        """获取数据库连接"""
        return psycopg2.connect(**self.config)
    
    def execute_query(self, sql, params=None, fetch_one=False):
        """执行查询语句"""
        conn = self.get_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        try:
            cur.execute(sql, params or ())
            if fetch_one:
                result = cur.fetchone()
            else:
                result = cur.fetchall()
            return result
        except Exception as e:
            raise e
        finally:
            cur.close()
            conn.close()
    
    def execute_update(self, sql, params=None):
        """执行更新语句"""
        conn = self.get_connection()
        cur = conn.cursor()
        try:
            cur.execute(sql, params or ())
            conn.commit()
            return cur.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cur.close()
            conn.close()
    
    def execute_insert(self, sql, params=None):
        """执行插入语句，返回插入的ID"""
        conn = self.get_connection()
        cur = conn.cursor()
        try:
            cur.execute(sql, params or ())
            conn.commit()
            return cur.fetchone()[0] if cur.description else None
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            cur.close()
            conn.close()

# 全局数据库实例
db = Database()
