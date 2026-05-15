from utils.db import db

class Goods:
    @staticmethod
    def find_by_id(goods_id):
        """根据ID查找商品"""
        sql = "SELECT * FROM goods WHERE goods_id = %s"
        return db.execute_query(sql, (goods_id,), fetch_one=True)
    
    @staticmethod
    def find_by_category(cat_id, page=1, pagesize=20):
        """根据分类查找商品"""
        offset = (page - 1) * pagesize
        sql = """
            SELECT * FROM goods 
            WHERE cat_id = %s 
            ORDER BY goods_id DESC 
            LIMIT %s OFFSET %s
        """
        return db.execute_query(sql, (cat_id, pagesize, offset))
    
    @staticmethod
    def find_all(page=1, pagesize=20):
        """获取所有商品"""
        offset = (page - 1) * pagesize
        sql = """
            SELECT * FROM goods 
            ORDER BY goods_id DESC 
            LIMIT %s OFFSET %s
        """
        return db.execute_query(sql, (pagesize, offset))
    
    @staticmethod
    def search(keyword, page=1, pagesize=20):
        """搜索商品"""
        offset = (page - 1) * pagesize
        sql = """
            SELECT * FROM goods 
            WHERE goods_name LIKE %s OR goods_desc LIKE %s
            ORDER BY goods_id DESC 
            LIMIT %s OFFSET %s
        """
        return db.execute_query(sql, (f'%{keyword}%', f'%{keyword}%', pagesize, offset))
    
    @staticmethod
    def count_by_category(cat_id=None):
        """统计商品数量"""
        if cat_id:
            sql = "SELECT COUNT(*) as count FROM goods WHERE cat_id = %s"
            result = db.execute_query(sql, (cat_id,), fetch_one=True)
        else:
            sql = "SELECT COUNT(*) as count FROM goods"
            result = db.execute_query(sql, fetch_one=True)
        return result['count'] if result else 0
    
    @staticmethod
    def get_hot_goods(limit=10):
        """获取热门商品"""
        sql = "SELECT * FROM goods WHERE is_hot = TRUE ORDER BY goods_id DESC LIMIT %s"
        return db.execute_query(sql, (limit,))
    
    @staticmethod
    def get_sale_goods(limit=10):
        """获取特惠商品"""
        sql = "SELECT * FROM goods WHERE is_sale = TRUE ORDER BY goods_id DESC LIMIT %s"
        return db.execute_query(sql, (limit,))

class Category:
    @staticmethod
    def find_all():
        """获取所有分类"""
        sql = "SELECT * FROM categories ORDER BY sort_order ASC"
        return db.execute_query(sql)
    
    @staticmethod
    def find_by_id(cat_id):
        """根据ID查找分类"""
        sql = "SELECT * FROM categories WHERE cat_id = %s"
        return db.execute_query(sql, (cat_id,), fetch_one=True)

class Banner:
    @staticmethod
    def find_by_banner_id(banner_id=1):
        """根据banner_id获取轮播图"""
        sql = """
            SELECT * FROM banners 
            WHERE banner_id = %s AND is_show = TRUE 
            ORDER BY sort_order ASC
        """
        return db.execute_query(sql, (banner_id,))
