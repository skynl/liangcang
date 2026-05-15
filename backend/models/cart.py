from utils.db import db

class Cart:
    @staticmethod
    def find_by_user(user_id):
        """获取用户的购物车列表"""
        sql = """
            SELECT c.*, g.goods_name, g.goods_thumb, g.price, g.stock
            FROM cart c 
            JOIN goods g ON c.goods_id = g.goods_id 
            WHERE c.user_id = %s
            ORDER BY c.created_at DESC
        """
        return db.execute_query(sql, (user_id,))
    
    @staticmethod
    def find_by_user_and_goods(user_id, goods_id):
        """获取用户购物车中的特定商品"""
        sql = """
            SELECT c.*, g.goods_name, g.goods_thumb, g.price, g.stock
            FROM cart c 
            JOIN goods g ON c.goods_id = g.goods_id 
            WHERE c.user_id = %s AND c.goods_id = %s
        """
        return db.execute_query(sql, (user_id, goods_id), fetch_one=True)
    
    @staticmethod
    def add(user_id, goods_id, quantity=1):
        """添加商品到购物车"""
        # 检查是否已存在
        existing = Cart.find_by_user_and_goods(user_id, goods_id)
        if existing:
            new_quantity = existing['quantity'] + quantity
            sql = "UPDATE cart SET quantity = %s, updated_at = NOW() WHERE cart_id = %s"
            db.execute_update(sql, (new_quantity, existing['cart_id']))
            return existing['cart_id']
        else:
            sql = """
                INSERT INTO cart (user_id, goods_id, quantity, created_at) 
                VALUES (%s, %s, %s, NOW()) RETURNING cart_id
            """
            return db.execute_insert(sql, (user_id, goods_id, quantity))
    
    @staticmethod
    def update_quantity(cart_id, user_id, quantity):
        """更新购物车商品数量"""
        if quantity <= 0:
            return Cart.delete(cart_id, user_id)
        
        sql = "UPDATE cart SET quantity = %s, updated_at = NOW() WHERE cart_id = %s AND user_id = %s"
        return db.execute_update(sql, (quantity, cart_id, user_id))
    
    @staticmethod
    def delete(cart_id, user_id):
        """删除购物车商品"""
        sql = "DELETE FROM cart WHERE cart_id = %s AND user_id = %s"
        return db.execute_update(sql, (cart_id, user_id))
    
    @staticmethod
    def clear(user_id):
        """清空用户购物车"""
        sql = "DELETE FROM cart WHERE user_id = %s"
        return db.execute_update(sql, (user_id,))
    
    @staticmethod
    def get_count(user_id):
        """获取购物车商品数量"""
        sql = "SELECT SUM(quantity) as count FROM cart WHERE user_id = %s"
        result = db.execute_query(sql, (user_id,), fetch_one=True)
        return result['count'] or 0
