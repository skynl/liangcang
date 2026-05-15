from flask import Blueprint, request
from models.cart import Cart
from utils.auth import token_required
from utils.response import success, error

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/api_cart', methods=['GET'])
@token_required
def get_cart(current_user_id):
    """获取购物车列表"""
    try:
        cart_items = Cart.find_by_user(current_user_id)
        return success(cart_items)
    except Exception as e:
        return error(str(e))

@cart_bp.route('/api_cart_add', methods=['POST'])
@token_required
def add_to_cart(current_user_id):
    """添加商品到购物车"""
    try:
        data = request.get_json()
        goods_id = data.get('goodsId')
        quantity = data.get('quantity', 1)

        if not goods_id:
            return error('缺少商品ID')

        Cart.add(current_user_id, goods_id, quantity)
        return success(message='添加成功')
    except Exception as e:
        return error(str(e))

@cart_bp.route('/api_cart_update', methods=['POST'])
@token_required
def update_cart(current_user_id):
    """更新购物车商品数量"""
    try:
        data = request.get_json()
        cart_id = data.get('cartId')
        quantity = data.get('quantity')

        if not cart_id or quantity is None:
            return error('参数不完整')

        Cart.update_quantity(cart_id, current_user_id, quantity)
        return success(message='更新成功')
    except Exception as e:
        return error(str(e))

@cart_bp.route('/api_cart_delete', methods=['POST'])
@token_required
def delete_cart_item(current_user_id):
    """删除购物车商品"""
    try:
        data = request.get_json()
        cart_id = data.get('cartId')

        if not cart_id:
            return error('缺少购物车ID')

        Cart.delete(cart_id, current_user_id)
        return success(message='删除成功')
    except Exception as e:
        return error(str(e))

@cart_bp.route('/api_cart_count', methods=['GET'])
@token_required
def get_cart_count(current_user_id):
    """获取购物车商品数量"""
    try:
        count = Cart.get_count(current_user_id)
        return success({'count': count})
    except Exception as e:
        return error(str(e))

@cart_bp.route('/api_cart_clear', methods=['POST'])
@token_required
def clear_cart(current_user_id):
    """清空购物车"""
    try:
        Cart.clear(current_user_id)
        return success(message='购物车已清空')
    except Exception as e:
        return error(str(e))
